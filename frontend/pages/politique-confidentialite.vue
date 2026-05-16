<script setup lang="ts">
useSeoMeta({ title: 'Politique de confidentialité', description: 'Politique de confidentialité BricobaTech.' })
</script>

<template>
  <div class="container-page max-w-4xl py-10">
    <Breadcrumbs :items="[{ label: 'Politique de confidentialité' }]" />
    <h1 class="section-title mt-6">Politique de confidentialité</h1>
    <div class="prose mt-6 max-w-none text-slate-700">
      <p>Cette page décrit la gestion prévue des données personnelles pour le MVP BricobaTech.</p>
      <p>Les données de compte, panier et commande servent uniquement au traitement de la demande client.</p>
      <p>Aucun secret de production ne doit être committé dans le dépôt.</p>
    </div>
  </div>
</template>
