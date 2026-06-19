<template>
  <div class="create-server">
    <div class="page-header">
      <router-link to="/" class="btn btn-sm">&#8592; Back</router-link>
      <h1>Create Server</h1>
    </div>

    <div class="wizard">
      <div class="type-selector">
        <h2>Server Type</h2>
        <div class="type-cards">
          <button
            :class="['type-card', 'card', { selected: form.server_type === 'vanilla' }]"
            @click="form.server_type = 'vanilla'"
          >
            <div class="type-icon">&#9878;</div>
            <h3>Vanilla</h3>
            <p>Standard Terraria server with no mods</p>
          </button>
          <button
            :class="['type-card', 'card', { selected: form.server_type === 'calamity' }]"
            @click="form.server_type = 'calamity'"
          >
            <div class="type-icon">&#9760;</div>
            <h3>Calamity</h3>
            <p>Terraria with the Calamity Mod</p>
          </button>
        </div>
      </div>

      <div class="config-section card">
        <h2>Configuration</h2>
        <div class="form-grid">
          <div class="form-group">
            <label>Server Name *</label>
            <input v-model="form.name" placeholder="My Terraria Server" />
          </div>

          <div class="form-group">
            <label>Port</label>
            <input v-model.number="form.port" type="number" min="7777" max="65535" />
          </div>

          <div class="form-group">
            <label>World Name</label>
            <input v-model="form.world_name" placeholder="world" />
          </div>

          <div class="form-group">
            <label>World Size</label>
            <select v-model="form.world_size">
              <option value="small">Small</option>
              <option value="medium">Medium</option>
              <option value="large">Large</option>
            </select>
          </div>

          <div class="form-group">
            <label>Difficulty</label>
            <select v-model="form.difficulty">
              <option value="journey">Journey</option>
              <option value="normal">Classic</option>
              <option value="expert">Expert</option>
              <option value="master">Master</option>
            </select>
          </div>

          <div class="form-group">
            <label>Max Players</label>
            <input v-model.number="form.max_players" type="number" min="1" max="255" />
          </div>

          <div class="form-group">
            <label>Seed (optional)</label>
            <input v-model="form.seed" placeholder="Random if empty" />
          </div>

          <div class="form-group">
            <label>Password (optional)</label>
            <input v-model="form.password" type="password" placeholder="No password if empty" />
          </div>
        </div>

        <div class="form-group">
          <label>Message of the Day</label>
          <input v-model="form.motd" placeholder="Welcome to the server!" />
        </div>

        <div class="form-group checkbox-group">
          <label>
            <input v-model="form.autostart" type="checkbox" />
            Auto-start on launch
          </label>
        </div>
      </div>

      <div class="actions">
        <button class="btn" @click="$router.push('/')">Cancel</button>
        <button
          class="btn btn-primary"
          :disabled="!form.name || creating"
          @click="handleCreate"
        >
          {{ creating ? "Creating..." : "Create Server" }}
        </button>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { reactive, ref } from "vue";
import { useRouter } from "vue-router";
import { useServerStore } from "@/stores";

const router = useRouter();
const store = useServerStore();
const creating = ref(false);

const form = reactive({
  name: "",
  server_type: "vanilla" as "vanilla" | "calamity",
  port: 7777,
  max_players: 8,
  world_name: "world",
  world_size: "medium" as "small" | "medium" | "large",
  difficulty: "normal" as "normal" | "expert" | "master" | "journey",
  seed: "",
  motd: "Welcome to the server!",
  password: "",
  autostart: false,
});

async function handleCreate() {
  if (!form.name) return;
  creating.value = true;
  try {
    const server = await store.createServer({
      name: form.name,
      server_type: form.server_type,
      port: form.port,
      max_players: form.max_players,
      world_name: form.world_name,
      world_size: form.world_size,
      difficulty: form.difficulty,
      seed: form.seed || undefined,
      motd: form.motd,
      password: form.password || undefined,
      autostart: form.autostart,
    });
    router.push(`/servers/${server.id}`);
  } catch {
    alert("Failed to create server");
  } finally {
    creating.value = false;
  }
}
</script>

<style scoped>
.page-header {
  display: flex;
  align-items: center;
  gap: 16px;
  margin-bottom: 24px;
}

.page-header h1 {
  font-size: 28px;
  font-weight: 700;
}

.type-cards {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 16px;
  margin-bottom: 24px;
}

.type-card {
  padding: 24px;
  cursor: pointer;
  text-align: center;
  border: 2px solid var(--border);
  background: var(--bg-card);
  transition: all 0.2s;
}

.type-card:hover {
  border-color: var(--accent);
}

.type-card.selected {
  border-color: var(--accent);
  background: rgba(233, 69, 96, 0.08);
}

.type-icon {
  font-size: 36px;
  margin-bottom: 8px;
}

.type-card h3 {
  font-size: 18px;
  margin-bottom: 4px;
}

.type-card p {
  font-size: 13px;
  color: var(--text-dim);
}

h2 {
  font-size: 18px;
  margin-bottom: 16px;
}

.config-section {
  padding: 24px;
  margin-bottom: 24px;
}

.form-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 16px;
}

.checkbox-group label {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 14px;
  color: var(--text);
}

.checkbox-group input[type="checkbox"] {
  width: auto;
}

.actions {
  display: flex;
  gap: 12px;
  justify-content: flex-end;
}

.actions .btn:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

@media (max-width: 640px) {
  .form-grid {
    grid-template-columns: 1fr;
  }
  .type-cards {
    grid-template-columns: 1fr;
  }
}
</style>