<script setup lang="ts">
const cart = useCartStore()
await cart.load().catch(() => undefined)

const api = useApi()
const deliveryMethod = ref<'pickup' | 'delivery'>('pickup')
const loading = ref(false)
const order = ref<Record<string, unknown> | null>(null)
const form = reactive({
  first_name: '',
  last_name: '',
  email: '',
  phone: '',
  company: '',
  vat_number: '',
  street: '',
  postal_code: '',
  city: '',
  country: 'Belgique'
})

const submit = async () => {
  loading.value = true
  try {
    const address = {
      first_name: form.first_name,
      last_name: form.last_name,
      company: form.company,
      vat_number: form.vat_number,
      street: form.street,
      postal_code: form.postal_code,
      city: form.city,
      country: form.country
    }
    order.value = await api.createOrder({
      cart_id: cart.cart?.id,
      email: form.email,
      phone: form.phone,
      billing_address: address,
      shipping_address: deliveryMethod.value === 'pickup' ? { pickup_store: 'BricobaTech Forest' } : address,
      delivery_method: deliveryMethod.value
    })
    await cart.load().catch(() => undefined)
  } finally {
    loading.value = false
  }
}

useSeoMeta({
  title: 'Checkout',
  description: 'Commande simulée BricobaTech avec paiement en attente.'
})
</script>

<template>
  <div class="container-page py-10">
    <Breadcrumbs :items="[{ label: 'Checkout' }]" />
    <h1 class="section-title mt-6">Checkout</h1>

    <div v-if="order" class="mt-8 rounded-lg border border-energy/30 bg-energy/10 p-6">
      <h2 class="text-2xl font-black text-night">Commande créée</h2>
      <p class="mt-2 text-slate-700">
        Paiement simulé avec statut pending. Votre numéro de commande est #{{ order.id }}.
      </p>
      <NuxtLink class="btn-primary mt-5" to="/">Retour boutique</NuxtLink>
    </div>

    <form v-else class="mt-8 grid gap-8 lg:grid-cols-[1fr_360px]" @submit.prevent="submit">
      <section class="space-y-6">
        <div class="rounded-lg border border-slate-200 p-5">
          <h2 class="text-xl font-black text-night">Mode de réception</h2>
          <div class="mt-4 grid gap-3 sm:grid-cols-2">
            <label class="rounded-lg border p-4" :class="deliveryMethod === 'pickup' ? 'border-energy bg-energy/5' : 'border-slate-200'">
              <input v-model="deliveryMethod" class="accent-energy" type="radio" value="pickup" />
              <span class="ml-2 font-bold">Retrait à Forest</span>
            </label>
            <label class="rounded-lg border p-4" :class="deliveryMethod === 'delivery' ? 'border-energy bg-energy/5' : 'border-slate-200'">
              <input v-model="deliveryMethod" class="accent-energy" type="radio" value="delivery" />
              <span class="ml-2 font-bold">Livraison à domicile</span>
            </label>
          </div>
        </div>

        <div class="rounded-lg border border-slate-200 p-5">
          <h2 class="text-xl font-black text-night">Coordonnées</h2>
          <div class="mt-4 grid gap-4 sm:grid-cols-2">
            <input v-model="form.first_name" class="rounded-md border border-slate-200 p-3" placeholder="Prénom" required />
            <input v-model="form.last_name" class="rounded-md border border-slate-200 p-3" placeholder="Nom" required />
            <input v-model="form.email" class="rounded-md border border-slate-200 p-3" placeholder="Email" type="email" required />
            <input v-model="form.phone" class="rounded-md border border-slate-200 p-3" placeholder="Téléphone" required />
            <input v-model="form.company" class="rounded-md border border-slate-200 p-3" placeholder="Société facultative" />
            <input v-model="form.vat_number" class="rounded-md border border-slate-200 p-3" placeholder="Numéro TVA facultatif" />
          </div>
        </div>

        <div class="rounded-lg border border-slate-200 p-5">
          <h2 class="text-xl font-black text-night">Adresse</h2>
          <div class="mt-4 grid gap-4 sm:grid-cols-2">
            <input v-model="form.street" class="rounded-md border border-slate-200 p-3 sm:col-span-2" placeholder="Adresse" required />
            <input v-model="form.postal_code" class="rounded-md border border-slate-200 p-3" placeholder="Code postal" required />
            <input v-model="form.city" class="rounded-md border border-slate-200 p-3" placeholder="Ville" required />
            <input v-model="form.country" class="rounded-md border border-slate-200 p-3 sm:col-span-2" placeholder="Pays" required />
          </div>
        </div>
      </section>

      <aside class="h-fit rounded-lg border border-slate-200 p-5">
        <h2 class="text-xl font-black text-night">Résumé</h2>
        <div class="mt-4 space-y-3 text-sm">
          <div v-for="item in cart.items" :key="item.id" class="flex justify-between gap-3">
            <span>{{ item.quantity }} x {{ item.product.name }}</span>
            <span>{{ item.total }} €</span>
          </div>
        </div>
        <div class="mt-4 border-t border-slate-200 pt-4 text-lg font-black text-night">
          Total {{ cart.total.toFixed(2) }} €
        </div>
        <button class="btn-primary mt-5 w-full" type="submit" :disabled="loading || !cart.items.length">
          Confirmer la commande
        </button>
      </aside>
    </form>
  </div>
</template>
