<script setup lang="ts">
import type { Product } from '~/types/api'

const api = useApi()
const { data } = await api.getGreenEnergy()
const products = computed<Product[]>(() => unwrapResults<Product>(data.value))

useSeoMeta({
  title: 'Énergie verte',
  description: 'Solutions durables BricobaTech: pompes à chaleur, boilers thermodynamiques, isolation, LED et ventilation.'
})
</script>

<template>
  <div>
    <section class="bg-night py-14 text-white">
      <div class="container-page">
        <p class="font-bold text-promo">Spécial rénovation durable</p>
        <h1 class="mt-3 text-4xl font-black">Énergie verte</h1>
        <p class="mt-4 max-w-3xl text-lg text-white/75">
          Produits techniques pour réduire la consommation, préparer les primes et moderniser les installations.
        </p>
      </div>
    </section>
    <section class="container-page py-10">
      <ProductGrid :products="products" />
    </section>
  </div>
</template>
