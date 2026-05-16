<script setup lang="ts">
useSeoMeta({ title: 'Mon compte', description: 'Espace client BricobaTech.' })
</script>

<template>
  <div class="container-page py-10">
    <Breadcrumbs :items="[{ label: 'Mon compte' }]" />
    <h1 class="section-title mt-6">Mon compte</h1>
    <div class="mt-6 grid gap-4 md:grid-cols-3">
      <NuxtLink class="rounded-lg border border-slate-200 p-5 font-bold text-night hover:border-energy" to="/compte/connexion">Connexion</NuxtLink>
      <NuxtLink class="rounded-lg border border-slate-200 p-5 font-bold text-night hover:border-energy" to="/compte/inscription">Inscription</NuxtLink>
      <NuxtLink class="rounded-lg border border-slate-200 p-5 font-bold text-night hover:border-energy" to="/favoris">Favoris</NuxtLink>
    </div>
  </div>
</template>
