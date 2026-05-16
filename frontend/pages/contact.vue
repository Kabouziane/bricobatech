<script setup lang="ts">
useSeoMeta({ title: 'Contact', description: 'Contacter BricobaTech Forest pour un conseil technique.' })
</script>

<template>
  <div class="container-page py-10">
    <Breadcrumbs :items="[{ label: 'Contact' }]" />
    <div class="mt-6 grid gap-8 lg:grid-cols-[1fr_380px]">
      <form class="rounded-lg border border-slate-200 p-6">
        <h1 class="section-title">Contact</h1>
        <div class="mt-6 grid gap-4 sm:grid-cols-2">
          <input class="rounded-md border border-slate-200 p-3" placeholder="Prénom" />
          <input class="rounded-md border border-slate-200 p-3" placeholder="Nom" />
          <input class="rounded-md border border-slate-200 p-3 sm:col-span-2" placeholder="Email" type="email" />
          <input class="rounded-md border border-slate-200 p-3 sm:col-span-2" placeholder="Téléphone" />
          <textarea class="min-h-36 rounded-md border border-slate-200 p-3 sm:col-span-2" placeholder="Votre demande technique" />
          <button class="btn-primary sm:col-span-2" type="button">Envoyer</button>
        </div>
      </form>
      <StoreInfoCard />
    </div>
  </div>
</template>
