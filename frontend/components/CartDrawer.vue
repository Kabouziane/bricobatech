<script setup lang="ts">
import { ShoppingBag, Trash2, X } from 'lucide-vue-next'

const cart = useCartStore()
</script>

<template>
  <Teleport to="body">
    <div v-if="cart.isOpen" class="fixed inset-0 z-50">
      <button class="absolute inset-0 bg-night/40" type="button" aria-label="Fermer le panier" @click="cart.isOpen = false" />
      <aside class="absolute right-0 top-0 flex h-full w-full max-w-md flex-col bg-white shadow-2xl">
        <header class="flex items-center justify-between border-b border-slate-200 p-4">
          <div class="flex items-center gap-2">
            <ShoppingBag class="h-5 w-5 text-energy" aria-hidden="true" />
            <h2 class="text-lg font-black text-night">Panier</h2>
          </div>
          <button class="rounded-md p-2 hover:bg-mist" type="button" @click="cart.isOpen = false">
            <X class="h-5 w-5" aria-hidden="true" />
            <span class="sr-only">Fermer</span>
          </button>
        </header>
        <div class="flex-1 overflow-y-auto p-4">
          <div v-if="cart.items.length" class="space-y-4">
            <article v-for="item in cart.items" :key="item.id" class="grid grid-cols-[72px_1fr] gap-3">
              <img :src="item.product.image" :alt="item.product.name" class="h-20 w-20 rounded-md bg-mist object-cover" />
              <div>
                <h3 class="text-sm font-bold text-night">{{ item.product.name }}</h3>
                <PriceDisplay :price="item.unit_price" />
                <div class="mt-2 flex items-center justify-between">
                  <QuantitySelector
                    :model-value="item.quantity"
                    @update:model-value="cart.update(item.id, $event)"
                  />
                  <button class="rounded-md p-2 text-slate-500 hover:bg-mist hover:text-rose-600" type="button" @click="cart.remove(item.id)">
                    <Trash2 class="h-4 w-4" aria-hidden="true" />
                    <span class="sr-only">Supprimer</span>
                  </button>
                </div>
              </div>
            </article>
          </div>
          <p v-else class="rounded-lg bg-mist p-6 text-center text-sm text-slate-600">
            Votre panier est vide.
          </p>
        </div>
        <footer class="border-t border-slate-200 p-4">
          <div class="flex items-center justify-between text-sm">
            <span>TVA incluse</span>
            <span>{{ new Intl.NumberFormat('fr-BE', { style: 'currency', currency: 'EUR' }).format(cart.vatTotal) }}</span>
          </div>
          <div class="mt-2 flex items-center justify-between text-xl font-black text-night">
            <span>Total</span>
            <span>{{ new Intl.NumberFormat('fr-BE', { style: 'currency', currency: 'EUR' }).format(cart.total) }}</span>
          </div>
          <NuxtLink class="btn-primary mt-4 w-full" to="/checkout" @click="cart.isOpen = false">
            Commander
          </NuxtLink>
        </footer>
      </aside>
    </div>
  </Teleport>
</template>
