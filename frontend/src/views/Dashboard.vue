<template>
  <div class="dashboard">
    <div class="dashboard-header">
      <div>
        <h1>Servers</h1>
        <p class="subtitle">Manage your Terraria server instances</p>
      </div>
      <router-link to="/servers/create" class="btn btn-primary">
        &#10010; Create Server
      </router-link>
    </div>

    <div v-if="store.loading" class="loading">Loading servers...</div>

    <div v-else-if="store.servers.length === 0" class="empty-state card">
      <h2>No servers yet</h2>
      <p>Create your first Terraria server to get started.</p>
      <router-link to="/servers/create" class="btn btn-primary" style="margin-top: 16px">
        &#10010; Create Server
      </router-link>
    </div>

    <div v-else class="server-grid">
      <div
        v-for="server in store.servers"
        :key="server.id"
        class="server-card card"
        @click="$router.push(`/servers/${server.id}`)"
      >
        <div class="server-card-header">
          <h3>{{ server.name }}</h3>
          <span :class="['status-badge', `status-${server.status}`]">
            {{ server.status }}
          </span>
        </div>
        <div class="server-card-body">
          <div class="server-meta">
            <span class="meta-label">Type</span>
            <span class="meta-value capitalize">{{ server.server_type }}</span>
          </div>
          <div class="server-meta">
            <span class="meta-label">Port</span>
            <span class="meta-value">{{ server.port }}</span>
          </div>
          <div class="server-meta">
            <span class="meta-label">Players</span>
            <span class="meta-value">{{ server.max_players }}</span>
          </div>
          <div class="server-meta">
            <span class="meta-label">World</span>
            <span class="meta-value">{{ server.world_name }}</span>
          </div>
        </div>
        <div class="server-card-actions" @click.stop>
          <button
            v-if="server.status === 'stopped'"
            class="btn btn-success btn-sm"
            @click="handleStart(server.id)"
          >
            Start
          </button>
          <button
            v-if="server.status === 'running'"
            class="btn btn-sm"
            @click="handleStop(server.id)"
          >
            Stop
          </button>
          <button
            v-if="server.status === 'running'"
            class="btn btn-sm"
            @click="handleRestart(server.id)"
          >
            Restart
          </button>
          <button
            class="btn btn-danger btn-sm"
            @click="handleDelete(server)"
          >
            Delete
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { onMounted } from "vue";
import { useServerStore } from "@/stores";
import type { TerrariaServer } from "@/types";

const store = useServerStore();

onMounted(() => {
  store.fetchServers();
});

async function handleStart(id: string) {
  try {
    await store.startServer(id);
  } catch {
    alert("Failed to start server");
  }
}

async function handleStop(id: string) {
  try {
    await store.stopServer(id);
  } catch {
    alert("Failed to stop server");
  }
}

async function handleRestart(id: string) {
  try {
    await store.restartServer(id);
  } catch {
    alert("Failed to restart server");
  }
}

async function handleDelete(server: TerrariaServer) {
  const msg = `Delete "${server.name}"? This cannot be undone.`;
  const removeData = confirm(msg + "\n\nClick OK to also delete world data, or Cancel to keep data.");
  try {
    await store.deleteServer(server.id, removeData);
  } catch {
    alert("Failed to delete server");
  }
}
</script>

<style scoped>
.dashboard-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: 24px;
}

.dashboard-header h1 {
  font-size: 28px;
  font-weight: 700;
}

.subtitle {
  color: var(--text-dim);
  font-size: 14px;
  margin-top: 4px;
}

.server-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
  gap: 16px;
}

.server-card {
  padding: 20px;
  cursor: pointer;
  transition: all 0.2s;
}

.server-card:hover {
  border-color: var(--accent);
  transform: translateY(-2px);
}

.server-card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 16px;
}

.server-card-header h3 {
  font-size: 18px;
  font-weight: 600;
}

.server-card-body {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 8px;
  margin-bottom: 16px;
}

.server-meta {
  display: flex;
  flex-direction: column;
  gap: 2px;
}

.meta-label {
  font-size: 11px;
  text-transform: uppercase;
  color: var(--text-dim);
  letter-spacing: 0.5px;
}

.meta-value {
  font-size: 14px;
  font-weight: 500;
}

.capitalize {
  text-transform: capitalize;
}

.server-card-actions {
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
  border-top: 1px solid var(--border);
  padding-top: 12px;
}
</style>