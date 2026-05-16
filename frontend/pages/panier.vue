<script setup lang="ts">
import { Trash2 } from 'lucide-vue-next'

const cart = useCartStore()
await cart.load().catch(() => undefined)

useSeoMeta({
  title: 'Panier',
  description: 'Panier BricobaTech avec retrait magasin ou livraison.'
})
</script>

<template>
  <div class="container-page py-10">
    <Breadcrumbs :items="[{ label: 'Panier' }]" />
    <h1 class="section-title mt-6">Panier</h1>
    <div class="mt-8 grid gap-8 lg:grid-cols-[1fr_360px]">
      <div class="space-y-4">
        <article v-for="item in cart.items" :key="item.id" class="grid gap-4 rounded-lg border border-slate-200 p-4 sm:grid-cols-[120px_1fr_auto]">
          <img :src="item.product.image" :alt="item.product.name" class="h-28 w-28 rounded-md bg-mist object-cover" />
          <div>
            <h2 class="font-black text-night">{{ item.product.name }}</h2>
            <p class="mt-1 text-sm text-slate-500">{{ item.product.sku }}</p>
            <div class="mt-3"><QuantitySelector :model-value="item.quantity" @update:model-value="cart.update(item.id, $event)" /></div>
          </div>
          <div class="flex items-start justify-between gap-4 sm:block sm:text-right">
            <PriceDisplay :price="item.total" />
            <button class="mt-3 rounded-md p-2 text-slate-500 hover:bg-mist hover:text-rose-600" type="button" @click="cart.remove(item.id)">
              <Trash2 class="h-4 w-4" aria-hidden="true" />
              <span class="sr-only">Supprimer</span>
            </button>
          </div>
        </article>
        <p v-if="!cart.items.length" class="rounded-lg bg-mist p-8 text-center text-slate-600">Votre panier est vide.</p>
      </div>
      <aside class="h-fit rounded-lg border border-slate-200 p-5">
        <h2 class="text-xl font-black text-night">Résumé</h2>
        <dl class="mt-4 space-y-3 text-sm">
          <div class="flex justify-between"><dt>Sous-total TVAC</dt><dd>{{ cart.total.toFixed(2) }} €</dd></div>
          <div class="flex justify-between"><dt>TVA incluse</dt><dd>{{ cart.vatTotal.toFixed(2) }} €</dd></div>
          <div class="flex justify-between border-t border-slate-200 pt-3 text-lg font-black text-night"><dt>Total</dt><dd>{{ cart.total.toFixed(2) }} €</dd></div>
        </dl>
        <NuxtLink class="btn-primary mt-5 w-full" to="/checkout">Passer commande</NuxtLink>
      </aside>
    </div>
  </div>
</template>
