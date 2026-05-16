<script setup lang="ts">
const api = useApi()
const { data: store } = await api.getStore()

useSeoMeta({
  title: 'Magasin BricobaTech Forest',
  description: 'Adresse, horaires, téléphone et retrait magasin BricobaTech à Forest.'
})
</script>

<template>
  <div class="container-page py-10">
    <Breadcrumbs :items="[{ label: 'Magasin' }]" />
    <div class="mt-6 grid gap-8 lg:grid-cols-[1fr_420px]">
      <section>
        <h1 class="section-title">BricobaTech Forest</h1>
        <p class="mt-4 max-w-3xl text-lg leading-8 text-slate-700">
          Un magasin local à Forest pour préparer vos travaux, retirer vos commandes et obtenir un avis technique
          sur matériaux, plomberie, chauffage et énergie verte.
        </p>
        <div class="mt-8 aspect-[16/9] rounded-lg bg-mist p-8">
          <div class="grid h-full place-items-center rounded-md border border-dashed border-slate-300 text-center">
            <div>
              <p class="text-2xl font-black text-night">Forest · Bruxelles</p>
              <p class="mt-2 text-slate-600">Chaussée de Bruxelles 123, 1190 Forest</p>
            </div>
          </div>
        </div>
      </section>
      <StoreInfoCard :store="store" />
    </div>
  </div>
</template>
