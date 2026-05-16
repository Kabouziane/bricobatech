<script setup lang="ts">
const route = useRoute()
const api = useApi()
const { data: post } = await api.getPost(String(route.params.slug))

useSeoMeta({
  title: () => post.value?.title || 'Conseil',
  description: () => post.value?.excerpt || 'Guide BricobaTech.'
})

useHead(() => ({
  script: post.value
    ? [
        {
          type: 'application/ld+json',
          children: JSON.stringify({
            '@context': 'https://schema.org',
            '@type': 'BlogPosting',
            headline: post.value.title,
            description: post.value.excerpt,
            datePublished: post.value.published_at,
            image: post.value.cover_image,
            publisher: { '@type': 'Organization', name: 'BricobaTech' }
          })
        }
      ]
    : []
}))
</script>

<template>
  <article v-if="post" class="container-page py-10">
    <Breadcrumbs :items="[{ label: 'Conseils', to: '/conseils' }, { label: post.title }]" />
    <div class="mt-8 max-w-4xl">
      <p class="text-sm font-bold uppercase text-energy">{{ post.category }}</p>
      <h1 class="mt-3 text-4xl font-black leading-tight text-night">{{ post.title }}</h1>
      <p class="mt-4 text-xl leading-8 text-slate-600">{{ post.excerpt }}</p>
    </div>
    <img :src="post.cover_image" :alt="post.title" class="mt-8 aspect-[16/7] w-full rounded-lg object-cover" />
    <div class="mt-8 max-w-3xl whitespace-pre-line text-lg leading-9 text-slate-700">{{ post.content }}</div>
    <section v-if="post.related_products?.length" class="mt-12">
      <h2 class="text-2xl font-black text-night">Produits associés</h2>
      <ProductGrid class="mt-6" :products="post.related_products" />
    </section>
  </article>
</template>
