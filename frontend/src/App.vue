<template>
  <div class="app-layout">
    <nav class="sidebar">
      <div class="sidebar-header">
        <h1 class="logo">TSHU</h1>
        <span class="logo-sub">Terraria Server Host</span>
      </div>
      <ul class="nav-links">
        <li>
          <router-link to="/" exact-active-class="active">
            <span class="nav-icon">&#9783;</span> Dashboard
          </router-link>
        </li>
        <li>
          <router-link to="/servers/create" active-class="active">
            <span class="nav-icon">&#10010;</span> New Server
          </router-link>
        </li>
      </ul>
    </nav>
    <main class="main-content">
      <router-view />
    </main>
  </div>
</template>

<style scoped>
.app-layout {
  display: flex;
  min-height: 100vh;
}

.sidebar {
  width: 240px;
  background: var(--bg-card);
  border-right: 1px solid var(--border);
  display: flex;
  flex-direction: column;
  position: fixed;
  top: 0;
  left: 0;
  bottom: 0;
  z-index: 10;
}

.sidebar-header {
  padding: 24px 20px;
  border-bottom: 1px solid var(--border);
}

.logo {
  font-size: 24px;
  font-weight: 800;
  color: var(--accent);
  letter-spacing: 2px;
}

.logo-sub {
  font-size: 11px;
  color: var(--text-dim);
  text-transform: uppercase;
  letter-spacing: 1px;
}

.nav-links {
  list-style: none;
  padding: 12px 0;
}

.nav-links li a {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 10px 20px;
  color: var(--text-dim);
  font-size: 14px;
  transition: all 0.2s;
}

.nav-links li a:hover {
  color: var(--text);
  background: var(--bg-card-hover);
}

.nav-links li a.active {
  color: var(--accent);
  background: rgba(233, 69, 96, 0.08);
  border-right: 3px solid var(--accent);
}

.nav-icon {
  font-size: 16px;
  width: 20px;
  text-align: center;
}

.main-content {
  flex: 1;
  margin-left: 240px;
  padding: 32px;
  min-height: 100vh;
}
</style>