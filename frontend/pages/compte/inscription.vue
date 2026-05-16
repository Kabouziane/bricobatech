<script setup lang="ts">
useSeoMeta({ title: 'Inscription', description: 'Créer un compte BricobaTech.' })
</script>

<template>
  <div class="container-page max-w-2xl py-10">
    <Breadcrumbs :items="[{ label: 'Inscription' }]" />
    <form class="mt-8 rounded-lg border border-slate-200 p-6">
      <h1 class="section-title">Créer un compte</h1>
      <div class="mt-6 grid gap-4 sm:grid-cols-2">
        <input class="rounded-md border border-slate-200 p-3" placeholder="Prénom" />
        <input class="rounded-md border border-slate-200 p-3" placeholder="Nom" />
        <input class="rounded-md border border-slate-200 p-3 sm:col-span-2" placeholder="Email" type="email" />
        <input class="rounded-md border border-slate-200 p-3 sm:col-span-2" placeholder="Mot de passe" type="password" />
        <label class="sm:col-span-2 flex items-center gap-2 text-sm"><input class="accent-energy" type="checkbox" /> Compte professionnel</label>
        <button class="btn-primary sm:col-span-2" type="button">Créer le compte</button>
      </div>
    </form>
  </div>
</template>
