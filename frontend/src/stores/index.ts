import { defineStore } from "pinia";
import { ref } from "vue";
import type { TerrariaServer, CreateServerPayload } from "@/types";
import { serversApi } from "@/api";

export const useServerStore = defineStore("servers", () => {
  const servers = ref<TerrariaServer[]>([]);
  const loading = ref(false);
  const error = ref<string | null>(null);

  async function fetchServers() {
    loading.value = true;
    error.value = null;
    try {
      servers.value = await serversApi.list();
    } catch (e: any) {
      error.value = e.message;
    } finally {
      loading.value = false;
    }
  }

  async function createServer(payload: CreateServerPayload) {
    const server = await serversApi.create(payload);
    servers.value.push(server);
    return server;
  }

  async function startServer(id: string) {
    const updated = await serversApi.start(id);
    const idx = servers.value.findIndex((s) => s.id === id);
    if (idx !== -1) servers.value[idx] = updated;
    return updated;
  }

  async function stopServer(id: string) {
    const updated = await serversApi.stop(id);
    const idx = servers.value.findIndex((s) => s.id === id);
    if (idx !== -1) servers.value[idx] = updated;
    return updated;
  }

  async function restartServer(id: string) {
    const updated = await serversApi.restart(id);
    const idx = servers.value.findIndex((s) => s.id === id);
    if (idx !== -1) servers.value[idx] = updated;
    return updated;
  }

  async function deleteServer(id: string, removeData = false) {
    await serversApi.delete(id, removeData);
    servers.value = servers.value.filter((s) => s.id !== id);
  }

  return {
    servers,
    loading,
    error,
    fetchServers,
    createServer,
    startServer,
    stopServer,
    restartServer,
    deleteServer,
  };
});