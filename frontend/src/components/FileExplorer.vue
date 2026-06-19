<template>
  <div class="file-explorer">
    <div class="file-header">
      <span>World Files</span>
      <button class="btn btn-sm" @click="fetchFiles(currentPath)">&#8635; Refresh</button>
    </div>
    <div v-if="currentPath" class="breadcrumb">
      <button class="btn btn-sm" @click="navigateTo('')">Root</button>
      <span v-for="(part, i) in pathParts" :key="i" class="breadcrumb-segment">
        / <button class="btn-link" @click="navigateTo(pathParts.slice(0, i + 1).join('/'))">{{ part }}</button>
      </span>
    </div>
    <div v-if="loading" class="loading">Loading...</div>
    <div v-else-if="error" class="error">{{ error }}</div>
    <div v-else-if="directory" class="file-list">
      <div
        v-for="entry in directory.entries"
        :key="entry.path"
        :class="['file-entry', { directory: entry.is_dir }]"
        @click="entry.is_dir && navigateTo(entry.path)"
      >
        <span class="file-icon">{{ entry.is_dir ? "&#128193;" : "&#128196;" }}</span>
        <span class="file-name">{{ entry.name }}</span>
        <span class="file-size" v-if="!entry.is_dir">{{ formatSize(entry.size) }}</span>
      </div>
      <div v-if="directory.entries.length === 0" class="empty-dir">
        Empty directory
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from "vue";
import { serversApi } from "@/api";
import type { DirectoryListing, FileResult } from "@/types";

const props = defineProps<{ serverId: string }>();

const currentPath = ref("");
const directory = ref<DirectoryListing | null>(null);
const currentFile = ref<FileResult | null>(null);
const loading = ref(false);
const error = ref("");

const pathParts = computed(() => currentPath.value.split("/").filter(Boolean));

onMounted(() => {
  fetchFiles("");
});

async function fetchFiles(path: string) {
  loading.value = true;
  error.value = "";
  try {
    const result = await serversApi.files(props.serverId, path);
    if (result.type === "directory") {
      directory.value = result as DirectoryListing;
      currentFile.value = null;
    } else {
      currentFile.value = result as FileResult;
      directory.value = null;
    }
  } catch (e: any) {
    error.value = e.message;
  } finally {
    loading.value = false;
  }
}

function navigateTo(path: string) {
  currentPath.value = path;
  fetchFiles(path);
}

function formatSize(bytes: number): string {
  if (bytes === 0) return "0 B";
  const k = 1024;
  const sizes = ["B", "KB", "MB", "GB"];
  const i = Math.floor(Math.log(bytes) / Math.log(k));
  return parseFloat((bytes / Math.pow(k, i)).toFixed(1)) + " " + sizes[i];
}
</script>

<style scoped>
.file-explorer {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.file-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-weight: 600;
}

.breadcrumb {
  display: flex;
  align-items: center;
  gap: 4px;
  font-size: 13px;
}

.breadcrumb-segment {
  color: var(--text-dim);
}

.btn-link {
  background: none;
  border: none;
  color: var(--accent);
  cursor: pointer;
  font-size: 13px;
  padding: 0;
}

.btn-link:hover {
  text-decoration: underline;
}

.file-list {
  background: var(--bg-card);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  overflow: hidden;
}

.file-entry {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 8px 12px;
  border-bottom: 1px solid var(--border);
  font-size: 14px;
  transition: background 0.1s;
}

.file-entry:last-child {
  border-bottom: none;
}

.file-entry.directory {
  cursor: pointer;
}

.file-entry:hover {
  background: var(--bg-card-hover);
}

.file-icon {
  font-size: 16px;
}

.file-name {
  flex: 1;
}

.file-size {
  color: var(--text-dim);
  font-size: 12px;
}

.empty-dir {
  padding: 20px;
  text-align: center;
  color: var(--text-dim);
}

.error {
  color: var(--danger);
}
</style>