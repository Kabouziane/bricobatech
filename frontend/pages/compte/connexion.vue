<script setup lang="ts">
useSeoMeta({ title: 'Connexion', description: 'Connexion client BricobaTech.' })
</script>

<template>
  <div class="container-page max-w-xl py-10">
    <Breadcrumbs :items="[{ label: 'Connexion' }]" />
    <form class="mt-8 rounded-lg border border-slate-200 p-6">
      <h1 class="section-title">Connexion</h1>
      <div class="mt-6 space-y-4">
        <input class="w-full rounded-md border border-slate-200 p-3" placeholder="Email" type="email" />
        <input class="w-full rounded-md border border-slate-200 p-3" placeholder="Mot de passe" type="password" />
        <button class="btn-primary w-full" type="button">Se connecter</button>
      </div>
    </form>
  </div>
</template>
