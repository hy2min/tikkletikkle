import BankMap from '@/components/BankMap.vue'
import { createRouter, createWebHistory } from 'vue-router'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    { path: '/',
      name:'MainView',
      component:()=>import('@/views/mainpage/MainPageView.vue')
    },
    {
      path:'/login',
      name:'LoginView',
      component:()=>import('@/views/accounts/LoginView.vue')
    },
    {
      path:'/register',
      name:'RegisterView',
      component:()=>import('@/views/accounts/RegisterView.vue')
    },
    {
      path:'/map',
      name:'BankMapView',
      component:() => import('@/views/map/BankMapView.vue')
    },
    {  
      path: '/community',
      children: [
        { path: '', component: () => import('@/views/community/CommunityList.vue') },
        { path: 'create', component: () => import('@/views/community/CommunityForm.vue') },
        { path: ':id', component: () => import('@/views/community/CommunityDetail.vue') },
        { path: ':id/edit', component: () => import('@/views/community/CommunityForm.vue') },
      ]
    },
    {
      path:'/profile',
      name:'ProfileView',
      component:()=>import('@/views/accounts/ProfileView.vue')
    },
    {
      path:'/youtube',
      name:'YouTubeView',
      component:()=>import('@/views/youtube/YouTubeView.vue')
    },
    {
      path:'/youtube/:videoId',
      name:'YouTubeDetailView',
      component:()=>import('@/views/youtube/YouTubeDetailView.vue')
    },
    {
      path: '/accounts/social/callback',
      name: 'SocialCallback',
      component: () => import('@/views/accounts/SocialCallBack.vue')
    },
    {
      path:'/deposit',
      name: 'DepositList',
      component:()=>import('@/views/products/DepositListView.vue')
    },
    {
      path:'/deposit/:id',
      name: 'DepositDetail',
      component:()=>import('@/views/products/DepositDetailView.vue')
    },
    {
      path:'/saving',
      name:'SavingList',
      component:()=>import('@/views/products/SavingListView.vue')
    },
    {
      path:'/saving/:id',
      name:'SavingDetail',
      component:()=>import('@/views/products/SavingDetailView.vue')
    },
    {
      path: '/:pathMatch(.*)*',
      name: 'NotFoundView',
      component: () => import('@/views/errors/NotFoundView.vue'),
      meta: { layout: 'blank' },
    },
    {
      path: '/recommend',
      name: 'RecommendedView',
      component: () => import('@/views/recommended/RecommendedView.vue')
    }
  ],
})

// youtube detail 로그인 해야함
// 
export default router
