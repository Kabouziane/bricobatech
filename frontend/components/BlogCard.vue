<script setup lang="ts">
import type { BlogPost } from '~/types/api'

defineProps<{ post: BlogPost }>()
</script>

<template>
  <article class="overflow-hidden rounded-lg border border-slate-200 bg-white transition hover:shadow-soft">
    <NuxtLink :to="`/conseils/${post.slug}`">
      <img :src="post.cover_image" :alt="post.title" class="aspect-[16/9] w-full bg-mist object-cover" loading="lazy" />
    </NuxtLink>
    <div class="p-5">
      <p class="text-xs font-bold uppercase text-energy">{{ post.category }}</p>
      <h3 class="mt-2 text-lg font-black leading-6 text-night">
        <NuxtLink :to="`/conseils/${post.slug}`">{{ post.title }}</NuxtLink>
      </h3>
      <p class="mt-3 line-clamp-3 text-sm text-slate-600">{{ post.excerpt }}</p>
    </div>
  </article>
</template>
