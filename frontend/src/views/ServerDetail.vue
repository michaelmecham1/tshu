<template>
  <div v-if="server" class="server-detail">
    <div class="detail-header">
      <div class="header-left">
        <router-link to="/" class="btn btn-sm">&#8592; Back</router-link>
        <div>
          <h1>{{ server.name }}</h1>
          <span :class="['status-badge', `status-${server.status}`]">
            {{ server.status }}
          </span>
        </div>
      </div>
      <div class="header-actions">
        <button
          v-if="server.status === 'stopped'"
          class="btn btn-success"
          @click="handleStart"
        >
          &#9654; Start
        </button>
        <button
          v-if="server.status === 'running'"
          class="btn"
          @click="handleStop"
        >
          &#9632; Stop
        </button>
        <button
          v-if="server.status === 'running'"
          class="btn"
          @click="handleRestart"
        >
          &#8634; Restart
        </button>
        <button class="btn btn-danger" @click="handleDelete">Delete</button>
      </div>
    </div>

    <div class="tabs">
      <button
        v-for="tab in tabs"
        :key="tab.key"
        :class="['tab', { active: activeTab === tab.key }]"
        @click="activeTab = tab.key"
      >
        {{ tab.label }}
      </button>
    </div>

    <div v-if="activeTab === 'overview'" class="tab-content">
      <div class="info-grid card">
        <div class="info-item">
          <span class="info-label">Server Type</span>
          <span class="info-value capitalize">{{ server.server_type }}</span>
        </div>
        <div class="info-item">
          <span class="info-label">Port</span>
          <span class="info-value">{{ server.port }}</span>
        </div>
        <div class="info-item">
          <span class="info-label">World Name</span>
          <span class="info-value">{{ server.world_name }}</span>
        </div>
        <div class="info-item">
          <span class="info-label">World Size</span>
          <span class="info-value capitalize">{{ server.world_size }}</span>
        </div>
        <div class="info-item">
          <span class="info-label">Difficulty</span>
          <span class="info-value capitalize">{{ server.difficulty }}</span>
        </div>
        <div class="info-item">
          <span class="info-label">Max Players</span>
          <span class="info-value">{{ server.max_players }}</span>
        </div>
        <div class="info-item">
          <span class="info-label">Seed</span>
          <span class="info-value">{{ server.seed || "Random" }}</span>
        </div>
        <div class="info-item">
          <span class="info-label">Password</span>
          <span class="info-value">{{ server.password ? "***" : "None" }}</span>
        </div>
        <div class="info-item">
          <span class="info-label">MOTD</span>
          <span class="info-value">{{ server.motd }}</span>
        </div>
        <div class="info-item">
          <span class="info-label">Auto-start</span>
          <span class="info-value">{{ server.autostart ? "Yes" : "No" }}</span>
        </div>
        <div class="info-item">
          <span class="info-label">Created</span>
          <span class="info-value">{{ formatDate(server.created_at) }}</span>
        </div>
        <div v-if="server.mods.length" class="info-item full-width">
          <span class="info-label">Mods</span>
          <span class="info-value">
            <span v-for="mod in server.mods" :key="mod" class="mod-tag">{{ mod }}</span>
          </span>
        </div>
      </div>
    </div>

    <div v-if="activeTab === 'console'" class="tab-content">
      <Console :server-id="server.id" :running="server.status === 'running'" />
    </div>

    <div v-if="activeTab === 'files'" class="tab-content">
      <FileExplorer :server-id="server.id" />
    </div>
  </div>

  <div v-else class="loading">Loading server...</div>
</template>

<script setup lang="ts">
import { ref, onMounted, onUnmounted } from "vue";
import { useRoute, useRouter } from "vue-router";
import { useServerStore } from "@/stores";
import Console from "@/components/Console.vue";
import FileExplorer from "@/components/FileExplorer.vue";
import type { TerrariaServer } from "@/types";
import { serversApi } from "@/api";

const route = useRoute();
const router = useRouter();
const store = useServerStore();
const server = ref<TerrariaServer | null>(null);
const activeTab = ref("overview");
const tabs = [
  { key: "overview", label: "Overview" },
  { key: "console", label: "Console" },
  { key: "files", label: "Files" },
];

let refreshInterval: ReturnType<typeof setInterval> | null = null;

onMounted(async () => {
  await store.fetchServers();
  server.value = store.servers.find((s) => s.id === route.params.id) || null;
  if (server.value) {
    refreshInterval = setInterval(refreshServer, 5000);
  }
});

onUnmounted(() => {
  if (refreshInterval) clearInterval(refreshInterval);
});

async function refreshServer() {
  if (!server.value) return;
  try {
    server.value = await serversApi.get(server.value.id);
  } catch {
    // server might be gone
  }
}

async function handleStart() {
  if (!server.value) return;
  try {
    server.value = await serversApi.start(server.value.id);
  } catch {
    alert("Failed to start server");
  }
}

async function handleStop() {
  if (!server.value) return;
  try {
    server.value = await serversApi.stop(server.value.id);
  } catch {
    alert("Failed to stop server");
  }
}

async function handleRestart() {
  if (!server.value) return;
  try {
    server.value = await serversApi.restart(server.value.id);
  } catch {
    alert("Failed to restart server");
  }
}

async function handleDelete() {
  if (!server.value) return;
  if (!confirm(`Delete "${server.value.name}"? This cannot be undone.`)) return;
  await store.deleteServer(server.value.id);
  router.push("/");
}

function formatDate(iso: string): string {
  return new Date(iso).toLocaleDateString(undefined, {
    year: "numeric",
    month: "short",
    day: "numeric",
    hour: "2-digit",
    minute: "2-digit",
  });
}
</script>

<style scoped>
.detail-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: 24px;
  flex-wrap: wrap;
  gap: 16px;
}

.header-left {
  display: flex;
  align-items: flex-start;
  gap: 16px;
}

.header-left h1 {
  font-size: 28px;
  font-weight: 700;
  margin-bottom: 4px;
}

.header-actions {
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
}

.tabs {
  display: flex;
  gap: 0;
  border-bottom: 2px solid var(--border);
  margin-bottom: 24px;
}

.tab {
  padding: 10px 20px;
  background: none;
  border: none;
  color: var(--text-dim);
  font-size: 14px;
  cursor: pointer;
  border-bottom: 2px solid transparent;
  margin-bottom: -2px;
  transition: all 0.2s;
}

.tab:hover {
  color: var(--text);
}

.tab.active {
  color: var(--accent);
  border-bottom-color: var(--accent);
}

.info-grid {
  display: grid;
  grid-template-columns: 1fr 1fr 1fr;
  gap: 16px;
  padding: 24px;
}

.info-item {
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.info-label {
  font-size: 11px;
  text-transform: uppercase;
  letter-spacing: 0.5px;
  color: var(--text-dim);
}

.info-value {
  font-size: 15px;
  font-weight: 500;
}

.capitalize {
  text-transform: capitalize;
}

.mod-tag {
  display: inline-block;
  padding: 2px 8px;
  background: rgba(233, 69, 96, 0.1);
  color: var(--accent);
  border-radius: 4px;
  font-size: 12px;
  margin-right: 4px;
}

.full-width {
  grid-column: 1 / -1;
}

@media (max-width: 768px) {
  .info-grid {
    grid-template-columns: 1fr;
  }
}
</style>