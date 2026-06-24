<script setup>
import { computed } from 'vue'

const props = defineProps({
  message: {
    type: Object,
    required: true
  }
})

const isUser = computed(() => props.message.role === 'user')

// Simple markdown-to-HTML converter (no external library needed)
const renderMarkdown = (text) => {
  if (!text) return ''

  return text
    // Bold
    .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
    // Headers
    .replace(/^## (.*?)$/gm, '<h2>$1</h2>')
    .replace(/^### (.*?)$/gm, '<h3>$1</h3>')
    // Inline code
    .replace(/`([^`]+)`/g, '<code>$1</code>')
    // Unordered lists (convert - items)
    .replace(/^- (.*?)$/gm, '<li>$1</li>')
    // Wrap consecutive <li> in <ul>
    .replace(/(<li>.*<\/li>\n?)+/gs, (match) => `<ul>${match}</ul>`)
    // Line breaks to paragraphs (double newline = paragraph break)
    .replace(/\n\n/g, '</p><p>')
    // Single newlines inside paragraphs
    .replace(/\n(?!<\/?(ul|li|h[23]|p))/g, '<br>')
    // Wrap in paragraph
    .replace(/^(?!<(ul|h[23]|p))/, '<p>')
    .replace(/(?<!>)$/, '</p>')
}

const renderedContent = computed(() => renderMarkdown(props.message.content))

const timeLabel = computed(() => {
  return new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })
})

const sourceLabel = computed(() => {
  const s = props.message.source
  if (!s || s === 'system') return null
  if (s === 'claude-api') return '✦ Claude API'
  if (s === 'rules-based') return '⚙ Rules Engine'
  if (s === 'rules-based-fallback') return '⚙ Fallback'
  if (s === 'backend-fallback') return '⚠ Offline Mode'
  if (s === 'error') return '⚠ Error'
  return null
})
</script>

<template>
  <!-- User message -->
  <div v-if="isUser" class="message user-message">
    <div class="bubble user-bubble">
      <p>{{ message.content }}</p>
    </div>
    <div class="avatar user-avatar">ME</div>
  </div>

  <!-- AI message -->
  <div v-else class="message ai-message">
    <div class="avatar ai-avatar">AI</div>
    <div class="bubble-wrap">
      <div class="bubble ai-bubble" v-html="renderedContent"></div>
      <div class="message-meta">
        <span v-if="sourceLabel" class="source-tag">{{ sourceLabel }}</span>
        <span class="time-tag">{{ timeLabel }}</span>
      </div>
    </div>
  </div>
</template>

<style scoped>
/* ── Message row ─────────────────────────────────────────────────── */
.message {
  display: flex;
  align-items: flex-start;
  gap: 10px;
  animation: fadeIn 0.2s ease;
}
@keyframes fadeIn {
  from { opacity: 0; transform: translateY(6px); }
  to   { opacity: 1; transform: translateY(0); }
}

.user-message {
  flex-direction: row-reverse;
}

/* ── Avatars ─────────────────────────────────────────────────────── */
.avatar {
  width: 32px;
  height: 32px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 10px;
  font-weight: 700;
  flex-shrink: 0;
  margin-top: 2px;
}
.ai-avatar {
  background: linear-gradient(135deg, var(--accent-green) 0%, #0096ff 100%);
  color: #000;
}
.user-avatar {
  background: var(--bg-elevated);
  border: 1px solid var(--border-subtle);
  color: var(--text-secondary);
}

/* ── Bubbles ─────────────────────────────────────────────────────── */
.bubble-wrap {
  display: flex;
  flex-direction: column;
  gap: 4px;
  max-width: calc(100% - 52px);
}

.bubble {
  padding: 12px 16px;
  border-radius: var(--radius-md);
  font-size: 14px;
  line-height: 1.65;
  word-break: break-word;
}

.ai-bubble {
  background: var(--bg-elevated);
  border: 1px solid var(--border-subtle);
  border-radius: 0 var(--radius-md) var(--radius-md) var(--radius-md);
  color: var(--text-primary);
}

.user-bubble {
  background: linear-gradient(135deg, #0d5e47, #0a4a5e);
  border: 1px solid rgba(0,212,160,0.2);
  border-radius: var(--radius-md) 0 var(--radius-md) var(--radius-md);
  color: var(--text-primary);
}

/* ── Markdown styles inside AI bubble ──────────────────────────── */
.ai-bubble :deep(h2) {
  font-size: 15px;
  font-weight: 600;
  color: var(--accent-green);
  margin-bottom: 8px;
  margin-top: 4px;
  letter-spacing: -0.01em;
}
.ai-bubble :deep(h3) {
  font-size: 13px;
  font-weight: 600;
  color: var(--text-primary);
  margin: 8px 0 4px;
}
.ai-bubble :deep(p) {
  margin: 0;
}
.ai-bubble :deep(p + p) {
  margin-top: 8px;
}
.ai-bubble :deep(ul) {
  padding-left: 18px;
  margin: 8px 0;
  display: flex;
  flex-direction: column;
  gap: 4px;
}
.ai-bubble :deep(li) {
  color: var(--text-secondary);
}
.ai-bubble :deep(strong) {
  color: var(--text-primary);
  font-weight: 600;
}
.ai-bubble :deep(code) {
  font-family: var(--font-mono);
  font-size: 12px;
  background: rgba(0,212,160,0.1);
  border: 1px solid rgba(0,212,160,0.2);
  border-radius: 4px;
  padding: 1px 6px;
  color: var(--accent-green);
}

/* ── Meta row ────────────────────────────────────────────────────── */
.message-meta {
  display: flex;
  align-items: center;
  gap: 8px;
  padding-left: 4px;
}
.source-tag {
  font-size: 10px;
  color: var(--text-muted);
  background: var(--bg-elevated);
  border: 1px solid var(--border-subtle);
  border-radius: 99px;
  padding: 1px 7px;
}
.time-tag {
  font-size: 11px;
  color: var(--text-muted);
  font-family: var(--font-mono);
}
</style>
