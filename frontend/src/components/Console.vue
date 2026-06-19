<template>
  <div class="console-container">
    <div class="console-header">
      <span>Server Console</span>
      <button class="btn btn-sm" @click="fetchLogs">&#8635; Refresh</button>
    </div>
    <div ref="outputRef" class="console-output">{{ logs || "No logs available. Start the server to see output." }}</div>
    <div v-if="running" class="console-input">
      <input
        v-model="command"
        placeholder="Enter command..."
        @keydown.enter="sendCommand"
        :disabled="!running"
      />
      <button class="btn btn-primary btn-sm" @click="sendCommand" :disabled="!command.trim()">Send</button>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, onUnmounted, nextTick } from "vue";
import { serversApi } from "@/api";

const props = defineProps<{
  serverId: string;
  running: boolean;
}>();

const logs = ref("");
const command = ref("");
const outputRef = ref<HTMLElement | null>(null);
let logInterval: ReturnType<typeof setInterval> | null = null;

onMounted(() => {
  fetchLogs();
  logInterval = setInterval(fetchLogs, 3000);
});

onUnmounted(() => {
  if (logInterval) clearInterval(logInterval);
});

async function fetchLogs() {
  try {
    const result = await serversApi.logs(props.serverId, 300);
    if (result.logs) {
      logs.value = result.logs;
      await nextTick();
      if (outputRef.value) {
        outputRef.value.scrollTop = outputRef.value.scrollHeight;
      }
    }
  } catch {
    // ignore
  }
}

async function sendCommand() {
  if (!command.value.trim()) return;
  try {
    await serversApi.command(props.serverId, command.value.trim());
    command.value = "";
    setTimeout(fetchLogs, 500);
  } catch {
    alert("Failed to send command");
  }
}
</script>

<style scoped>
.console-container {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.console-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-weight: 600;
}

.console-output {
  min-height: 400px;
}

.console-input {
  display: flex;
  gap: 8px;
}

.console-input input {
  flex: 1;
}
</style>