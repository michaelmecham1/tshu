import { createRouter, createWebHistory } from "vue-router";

const routes = [
  {
    path: "/",
    name: "Dashboard",
    component: () => import("@/views/Dashboard.vue"),
  },
  {
    path: "/servers/create",
    name: "CreateServer",
    component: () => import("@/views/ServerCreate.vue"),
  },
  {
    path: "/servers/:id",
    name: "ServerDetail",
    component: () => import("@/views/ServerDetail.vue"),
    props: true,
  },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

export default router;