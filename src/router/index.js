import { createRouter, createWebHistory } from 'vue-router'

import Dashboard from '../views/Dashboard.vue'
import Datasets from '../views/Datasets.vue'
import Analysis from '../views/Analysis.vue'
import Results from '../views/Results.vue'
import Settings from '../views/Settings.vue'
import SingleRules from '../views/SingleRules.vue'
import CompositeRules from '../views/CompositeRules.vue'

const routes = [
  {
    path: '/',
    redirect: '/dashboard'
  },
  {
    path: '/dashboard',
    name: 'Dashboard',
    component: Dashboard
  },
  {
    path: '/datasets',
    name: 'Datasets',
    component: Datasets
  },
  {
    path: '/analysis',
    name: 'Analysis',
    component: Analysis
  },
  {
    path: '/results',
    name: 'Results',
    component: Results
  },
  {
    path: '/rules',
    name: 'SingleRules',
    component: SingleRules
  },
  {
    path: '/composite-rules',
    name: 'CompositeRules',
    component: CompositeRules
  },
  {
    path: '/settings',
    name: 'Settings',
    component: Settings
  }
]

const router = createRouter({
  history: createWebHistory(process.env.BASE_URL),
  routes
})

export default router

