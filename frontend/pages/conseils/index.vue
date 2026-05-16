<script setup lang="ts">
import type { BlogPost } from '~/types/api'

const api = useApi()
const { data } = await api.getBlog()
const posts = computed<BlogPost[]>(() => unwrapResults<BlogPost>(data.value))

useSeoMeta({
  title: 'Conseils et guides',
  description: 'Guides BricobaTech pour rénovation, pompes à chaleur, isolation, plomberie et outillage.'
})
</script>

<template>
  <div class="container-page py-10">
    <Breadcrumbs :items="[{ label: 'Conseils' }]" />
    <h1 class="section-title mt-6">Conseils & guides</h1>
    <div class="mt-8 grid gap-4 md:grid-cols-3">
      <BlogCard v-for="post in posts" :key="post.id" :post="post" />
    </div>
  </div>
</template>
