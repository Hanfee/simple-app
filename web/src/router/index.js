import { createRouter, createWebHistory } from 'vue-router'
import UserListView from '../components/UserListView.vue'

const routes = [
  { path: '/', component: UserListView }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router
