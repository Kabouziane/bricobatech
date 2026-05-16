<template>
  <section class="bg-night text-white">
    <div class="container-page grid min-h-[470px] items-center gap-10 py-12 lg:grid-cols-[1.05fr_0.95fr]">
      <div>
        <p class="inline-flex rounded-full bg-promo px-3 py-1 text-sm font-extrabold text-night">
          Promo énergie verte
        </p>
        <h1 class="mt-5 max-w-3xl text-4xl font-black leading-tight md:text-6xl">
          BricobaTech
        </h1>
        <p class="mt-5 max-w-2xl text-xl leading-8 text-white/80">
          Jusqu’à -15% sur les pompes à chaleur, boilers thermodynamiques et équipements basse consommation.
        </p>
        <div class="mt-8 flex flex-wrap gap-3">
          <NuxtLink class="btn-primary" to="/promos">Voir les promos</NuxtLink>
          <NuxtLink class="btn-secondary border-white/20 bg-white/10 text-white hover:bg-white hover:text-night" to="/contact">
            Demander un conseil technique
          </NuxtLink>
        </div>
      </div>
      <div class="relative overflow-hidden rounded-lg bg-white/8 p-4">
        <div class="grid grid-cols-2 gap-3">
          <div class="rounded-lg bg-white p-4 text-night">
            <p class="text-sm font-bold text-energy">Pompes à chaleur</p>
            <p class="mt-8 text-3xl font-black">8-12 kW</p>
            <p class="mt-2 text-sm text-slate-600">Air/eau et accessoires</p>
          </div>
          <div class="rounded-lg bg-promo p-4 text-night">
            <p class="text-sm font-bold">Prime énergie</p>
            <p class="mt-8 text-3xl font-black">à vérifier</p>
            <p class="mt-2 text-sm">Produits éligibles signalés</p>
          </div>
          <div class="col-span-2 rounded-lg bg-energy p-5 text-white">
            <p class="text-sm font-semibold">Retrait magasin</p>
            <p class="mt-3 text-3xl font-black">BricobaTech Forest</p>
            <p class="mt-2 text-white/80">Chaussée de Bruxelles 123 · 1190 Forest</p>
          </div>
        </div>
      </div>
    </div>
  </section>
</template>
