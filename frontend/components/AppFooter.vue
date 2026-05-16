<template>
  <footer class="mt-16 border-t border-slate-200 bg-night text-white">
    <div class="container-page grid gap-8 py-12 md:grid-cols-4">
      <div>
        <div class="flex items-center gap-2">
          <span class="grid h-10 w-10 place-items-center rounded-md bg-energy font-black">BT</span>
          <span class="text-xl font-black">BricobaTech</span>
        </div>
        <p class="mt-4 text-sm text-white/70">
          Magasin belge à Forest pour matériaux, outillage et solutions d’énergie verte.
        </p>
      </div>
      <div>
        <h3 class="font-bold">Boutique</h3>
        <ul class="mt-3 space-y-2 text-sm text-white/70">
          <li><NuxtLink to="/promos">Promos</NuxtLink></li>
          <li><NuxtLink to="/categories">Catégories</NuxtLink></li>
          <li><NuxtLink to="/energie-verte">Énergie verte</NuxtLink></li>
          <li><NuxtLink to="/panier">Panier</NuxtLink></li>
        </ul>
      </div>
      <div>
        <h3 class="font-bold">Conseils</h3>
        <ul class="mt-3 space-y-2 text-sm text-white/70">
          <li><NuxtLink to="/conseils">Guides travaux</NuxtLink></li>
          <li><NuxtLink to="/pompes-a-chaleur">Pompes à chaleur</NuxtLink></li>
          <li><NuxtLink to="/chaudieres">Chaudières</NuxtLink></li>
          <li><NuxtLink to="/boilers-thermodynamiques">Boilers thermodynamiques</NuxtLink></li>
        </ul>
      </div>
      <div>
        <h3 class="font-bold">BricobaTech Forest</h3>
        <p class="mt-3 text-sm text-white/70">
          Chaussée de Bruxelles 123<br />
          1190 Forest, Belgique<br />
          +32 2 000 00 00
        </p>
      </div>
    </div>
    <div class="border-t border-white/10">
      <div class="container-page flex flex-col gap-3 py-5 text-sm text-white/60 md:flex-row md:items-center md:justify-between">
        <p>© 2026 BricobaTech. Données de démonstration.</p>
        <div class="flex gap-4">
          <NuxtLink to="/conditions-generales">Conditions générales</NuxtLink>
          <NuxtLink to="/politique-confidentialite">Confidentialité</NuxtLink>
        </div>
      </div>
    </div>
  </footer>
</template>
