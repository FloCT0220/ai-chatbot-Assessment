<script setup>
import { ref, nextTick, onMounted } from 'vue'
import axios from 'axios'
import MessageBubble from './MessageBubble.vue'

// ── State ─────────────────────────────────────────────────────────
const messages = ref([])
const userInput = ref('')
const isLoading = ref(false)
const chatBody = ref(null)
const inputRef = ref(null)

// Backend URL — in Docker this is the nginx proxy; locally it's the Spring Boot port
const BACKEND_URL = import.meta.env.VITE_BACKEND_URL || '/api'

// ── Suggested prompts ─────────────────────────────────────────────
const suggestions = [
  '📈 What is a bullish trend?',
  '🛡️ How do I manage trading risk?',
  '📊 Explain RSI and MACD',
  '₿ Tips for crypto trading',
  '📉 What is bearish momentum?',
  '💱 How does forex trading work?'
]

// ── Helpers ────────────────────────────────────────────────────────
const scrollToBottom = async () => {
  await nextTick()
  if (chatBody.value) {
    chatBody.value.scrollTop = chatBody.value.scrollHeight
  }
}

const addMessage = (role, content, source = null) => {
  messages.value.push({ role, content, source, id: Date.now() + Math.random() })
  scrollToBottom()
}

// ── Send message ───────────────────────────────────────────────────
const sendMessage = async (text = null) => {
  const message = (text || userInput.value).trim()
  if (!message || isLoading.value) return

  userInput.value = ''
  addMessage('user', message)
  isLoading.value = true

  try {
    const response = await axios.post(`${BACKEND_URL}/chat`, { message })
    const { reply, source, error } = response.data
    addMessage('assistant', reply, source)
    if (error) console.warn('AI service note:', error)
  } catch (err) {
    addMessage(
      'assistant',
      '⚠️ Could not reach the trading AI. Please check your connection and try again.',
      'error'
    )
    console.error('Chat error:', err)
  } finally {
    isLoading.value = false
    await nextTick()
    inputRef.value?.focus()
  }
}

const handleKeydown = (e) => {
  if (e.key === 'Enter' && !e.shiftKey) {
    e.preventDefault()
    sendMessage()
  }
}

// ── Init with welcome message ──────────────────────────────────────
onMounted(() => {
  addMessage(
    'assistant',
    '## Welcome to TradeMind AI 🚀\n\nI\'m your intelligent trading assistant. Ask me about:\n- Technical indicators (RSI, MACD, moving averages)\n- Risk management strategies\n- Bull and bear market conditions\n- Cryptocurrency and forex\n- Support & resistance levels\n\nWhat would you like to know today?',
    'system'
  )
  inputRef.value?.focus()
})
</script>

<template>
  <div class="app-layout">
    <!-- ── Sidebar ──────────────────────────────────────────────── -->
    <aside class="sidebar">
      <div class="sidebar-logo">
        <span class="logo-icon">⬡</span>
        <span class="logo-text">TradeMind<span class="logo-accent">AI</span></span>
      </div>

      <div class="sidebar-section">
        <p class="sidebar-label">Quick Questions</p>
        <ul class="suggestion-list">
          <li
            v-for="(s, i) in suggestions"
            :key="i"
            class="suggestion-item"
            @click="sendMessage(s.replace(/^[^\s]+\s/, ''))"
          >
            {{ s }}
          </li>
        </ul>
      </div>

      <div class="sidebar-footer">
        <div class="status-badge">
          <span class="status-dot"></span>
          AI Online
        </div>
        <p class="disclaimer">Not financial advice. Trade responsibly.</p>
      </div>
    </aside>

    <!-- ── Main chat panel ─────────────────────────────────────── -->
    <main class="chat-panel">
      <!-- Header -->
      <header class="chat-header">
        <div class="header-left">
          <div class="header-icon">📊</div>
          <div>
            <h1 class="header-title">Trading Assistant</h1>
            <p class="header-sub">Powered by AI · Always improving</p>
          </div>
        </div>
        <div class="header-ticker">
          <span class="ticker-item green">BTC ▲ 2.4%</span>
          <span class="ticker-item red">ETH ▼ 0.8%</span>
          <span class="ticker-item green">SPY ▲ 0.3%</span>
        </div>
      </header>

      <!-- Messages -->
      <div class="chat-body" ref="chatBody">
        <div class="messages-inner">
          <MessageBubble
            v-for="msg in messages"
            :key="msg.id"
            :message="msg"
          />

          <!-- Typing indicator -->
          <div v-if="isLoading" class="typing-indicator">
            <div class="typing-avatar">AI</div>
            <div class="typing-dots">
              <span></span><span></span><span></span>
            </div>
          </div>
        </div>
      </div>

      <!-- Input bar -->
      <footer class="chat-footer">
        <div class="input-wrapper">
          <textarea
            ref="inputRef"
            v-model="userInput"
            class="chat-input"
            placeholder="Ask about trading strategies, indicators, risk management..."
            rows="1"
            :disabled="isLoading"
            @keydown="handleKeydown"
          ></textarea>
          <button
            class="send-btn"
            :disabled="!userInput.trim() || isLoading"
            @click="sendMessage()"
            title="Send (Enter)"
          >
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5">
              <line x1="22" y1="2" x2="11" y2="13"></line>
              <polygon points="22 2 15 22 11 13 2 9 22 2"></polygon>
            </svg>
          </button>
        </div>
        <p class="footer-hint">Press <kbd>Enter</kbd> to send · <kbd>Shift+Enter</kbd> for new line</p>
      </footer>
    </main>
  </div>
</template>

<style scoped>
/* ── Layout ──────────────────────────────────────────────────────── */
.app-layout {
  display: flex;
  height: 100vh;
  overflow: hidden;
}

/* ── Sidebar ─────────────────────────────────────────────────────── */
.sidebar {
  width: 260px;
  flex-shrink: 0;
  background: var(--bg-surface);
  border-right: 1px solid var(--border-subtle);
  display: flex;
  flex-direction: column;
  padding: 24px 16px;
  gap: 28px;
}

.sidebar-logo {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 0 4px;
}
.logo-icon {
  font-size: 22px;
  color: var(--accent-green);
  line-height: 1;
}
.logo-text {
  font-size: 18px;
  font-weight: 700;
  letter-spacing: -0.02em;
  color: var(--text-primary);
}
.logo-accent { color: var(--accent-green); }

.sidebar-label {
  font-size: 10px;
  font-weight: 600;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--text-muted);
  margin-bottom: 10px;
  padding: 0 4px;
}

.suggestion-list {
  list-style: none;
  display: flex;
  flex-direction: column;
  gap: 4px;
}
.suggestion-item {
  padding: 9px 12px;
  border-radius: var(--radius-sm);
  font-size: 13px;
  color: var(--text-secondary);
  cursor: pointer;
  transition: all 0.15s ease;
  border: 1px solid transparent;
}
.suggestion-item:hover {
  background: var(--bg-elevated);
  color: var(--text-primary);
  border-color: var(--border-subtle);
}

.sidebar-footer {
  margin-top: auto;
  display: flex;
  flex-direction: column;
  gap: 10px;
  padding: 0 4px;
}
.status-badge {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 12px;
  font-weight: 500;
  color: var(--accent-green);
}
.status-dot {
  width: 7px;
  height: 7px;
  border-radius: 50%;
  background: var(--accent-green);
  box-shadow: 0 0 6px var(--accent-green);
  animation: pulse 2s infinite;
}
@keyframes pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.4; }
}
.disclaimer {
  font-size: 11px;
  color: var(--text-muted);
  line-height: 1.5;
}

/* ── Chat panel ──────────────────────────────────────────────────── */
.chat-panel {
  flex: 1;
  display: flex;
  flex-direction: column;
  overflow: hidden;
  background: var(--bg-base);
}

/* Header */
.chat-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 16px 28px;
  background: var(--bg-surface);
  border-bottom: 1px solid var(--border-subtle);
  flex-shrink: 0;
}
.header-left {
  display: flex;
  align-items: center;
  gap: 14px;
}
.header-icon {
  font-size: 24px;
  line-height: 1;
}
.header-title {
  font-size: 17px;
  font-weight: 600;
  color: var(--text-primary);
  letter-spacing: -0.01em;
}
.header-sub {
  font-size: 12px;
  color: var(--text-muted);
}
.header-ticker {
  display: flex;
  gap: 16px;
}
.ticker-item {
  font-family: var(--font-mono);
  font-size: 12px;
  font-weight: 500;
}
.ticker-item.green { color: var(--accent-green); }
.ticker-item.red   { color: var(--accent-red); }

/* Messages */
.chat-body {
  flex: 1;
  overflow-y: auto;
  padding: 24px 0;
}
.messages-inner {
  max-width: 780px;
  margin: 0 auto;
  padding: 0 24px;
  display: flex;
  flex-direction: column;
  gap: 16px;
}

/* Typing indicator */
.typing-indicator {
  display: flex;
  align-items: center;
  gap: 10px;
}
.typing-avatar {
  width: 32px;
  height: 32px;
  border-radius: 50%;
  background: linear-gradient(135deg, var(--accent-green), #0096ff);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 10px;
  font-weight: 700;
  color: #000;
  flex-shrink: 0;
}
.typing-dots {
  display: flex;
  gap: 4px;
  padding: 12px 16px;
  background: var(--bg-elevated);
  border-radius: 0 var(--radius-md) var(--radius-md) var(--radius-md);
  border: 1px solid var(--border-subtle);
}
.typing-dots span {
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: var(--text-muted);
  animation: bounce 1.2s infinite;
}
.typing-dots span:nth-child(2) { animation-delay: 0.2s; }
.typing-dots span:nth-child(3) { animation-delay: 0.4s; }
@keyframes bounce {
  0%, 80%, 100% { transform: translateY(0); opacity: 0.4; }
  40% { transform: translateY(-5px); opacity: 1; }
}

/* Input footer */
.chat-footer {
  padding: 16px 24px 20px;
  background: var(--bg-surface);
  border-top: 1px solid var(--border-subtle);
  flex-shrink: 0;
}
.input-wrapper {
  max-width: 780px;
  margin: 0 auto;
  display: flex;
  gap: 10px;
  align-items: flex-end;
}
.chat-input {
  flex: 1;
  background: var(--bg-elevated);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-md);
  padding: 12px 16px;
  font-family: var(--font-ui);
  font-size: 14px;
  color: var(--text-primary);
  resize: none;
  outline: none;
  min-height: 46px;
  max-height: 120px;
  overflow-y: auto;
  transition: border-color 0.15s ease;
  line-height: 1.5;
}
.chat-input:focus {
  border-color: var(--border-active);
}
.chat-input::placeholder { color: var(--text-muted); }
.chat-input:disabled { opacity: 0.5; cursor: not-allowed; }

.send-btn {
  width: 46px;
  height: 46px;
  border-radius: var(--radius-sm);
  background: var(--accent-green);
  border: none;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #000;
  flex-shrink: 0;
  transition: all 0.15s ease;
}
.send-btn:hover:not(:disabled) {
  background: #00f0b8;
  transform: scale(1.05);
}
.send-btn:disabled {
  opacity: 0.35;
  cursor: not-allowed;
  transform: none;
}

.footer-hint {
  max-width: 780px;
  margin: 8px auto 0;
  font-size: 11px;
  color: var(--text-muted);
  text-align: right;
  padding: 0 2px;
}
kbd {
  background: var(--bg-elevated);
  border: 1px solid var(--border-subtle);
  border-radius: 3px;
  padding: 1px 5px;
  font-family: var(--font-mono);
  font-size: 10px;
}

/* ── Responsive ──────────────────────────────────────────────────── */
@media (max-width: 768px) {
  .sidebar { display: none; }
  .header-ticker { display: none; }
  .chat-header { padding: 14px 16px; }
  .chat-body { padding: 16px 0; }
  .messages-inner { padding: 0 12px; }
  .input-wrapper { max-width: 100%; }
  .footer-hint { max-width: 100%; }
}
</style>
