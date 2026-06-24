<script setup>
import ChatInterface from './components/ChatInterface.vue'
</script>

<template>
  <div id="app-root">
    <ChatInterface />
  </div>
</template>

<style>
/* ── Global Reset & Base ─────────────────────────────────────────── */
*, *::before, *::after {
  box-sizing: border-box;
  margin: 0;
  padding: 0;
}

:root {
  /* Dark trading terminal palette */
  --bg-base:       #0a0d14;
  --bg-surface:    #111827;
  --bg-elevated:   #1a2236;
  --bg-card:       #1e2d45;

  --accent-green:  #00d4a0;
  --accent-amber:  #f59e0b;
  --accent-red:    #ef4444;
  --accent-blue:   #3b82f6;

  --text-primary:  #e2e8f0;
  --text-secondary:#94a3b8;
  --text-muted:    #475569;

  --border-subtle: rgba(255,255,255,0.06);
  --border-active: rgba(0,212,160,0.35);

  --font-ui:    'Space Grotesk', sans-serif;
  --font-mono:  'JetBrains Mono', monospace;

  --radius-sm:  6px;
  --radius-md:  12px;
  --radius-lg:  18px;
}

html, body {
  height: 100%;
  background: var(--bg-base);
  color: var(--text-primary);
  font-family: var(--font-ui);
  font-size: 15px;
  line-height: 1.6;
  -webkit-font-smoothing: antialiased;
}

#app-root {
  height: 100vh;
  display: flex;
  flex-direction: column;
}

/* ── Scrollbar Styling ───────────────────────────────────────────── */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb {
  background: var(--text-muted);
  border-radius: 99px;
}
</style>
