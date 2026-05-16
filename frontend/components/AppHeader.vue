<script setup lang="ts">
import { Heart, Menu, ShoppingCart, UserRound } from 'lucide-vue-next'

const cart = useCartStore()
onMounted(() => cart.load().catch(() => undefined))
</script>

<template>
  <header class="sticky top-0 z-40 border-b border-slate-200 bg-white/95 backdrop-blur">
    <div class="bg-night text-white">
      <div class="container-page flex items-center justify-between py-2 text-xs sm:text-sm">
        <p>Retrait à Forest · Conseils techniques énergie verte · Paiement sécurisé</p>
        <NuxtLink to="/contact" class="font-semibold text-promo">contact@bricobatech.be</NuxtLink>
      </div>
    </div>
    <div class="container-page grid grid-cols-[auto_1fr_auto] items-center gap-3 py-3 lg:grid-cols-[260px_1fr_auto]">
      <NuxtLink to="/" class="flex items-center gap-2 text-night">
        <span class="grid h-10 w-10 place-items-center rounded-md bg-energy font-black text-white">BT</span>
        <span class="hidden sm:block">
          <span class="block text-xl font-black">BricobaTech</span>
          <span class="block text-xs font-semibold text-energy">Matériaux & énergie durable</span>
        </span>
      </NuxtLink>
      <SearchBar />
      <div class="flex items-center gap-2">
        <StoreSelector />
        <NuxtLink class="hidden rounded-md p-2 text-night hover:bg-mist md:inline-flex" to="/compte" title="Compte">
          <UserRound class="h-5 w-5" aria-hidden="true" />
        </NuxtLink>
        <NuxtLink class="hidden rounded-md p-2 text-night hover:bg-mist md:inline-flex" to="/favoris" title="Favoris">
          <Heart class="h-5 w-5" aria-hidden="true" />
        </NuxtLink>
        <button class="relative rounded-md p-2 text-night hover:bg-mist" type="button" title="Panier" @click="cart.isOpen = true">
          <ShoppingCart class="h-5 w-5" aria-hidden="true" />
          <span class="absolute -right-1 -top-1 rounded-full bg-promo px-1.5 text-xs font-bold text-night">
            {{ cart.count }}
          </span>
        </button>
        <button class="rounded-md p-2 text-night hover:bg-mist lg:hidden" type="button" title="Menu">
          <Menu class="h-5 w-5" aria-hidden="true" />
        </button>
      </div>
    </div>
    <CategoryMegaMenu />
  </header>
</template>
