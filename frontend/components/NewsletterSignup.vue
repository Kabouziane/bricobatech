<script setup lang="ts">
import { Mail } from 'lucide-vue-next'

const email = ref('')
const submitted = ref(false)
</script>

<template>
  <section class="bg-mist py-12">
    <div class="container-page grid gap-6 md:grid-cols-[1fr_auto] md:items-center">
      <div>
        <h2 class="section-title">Recevoir les offres techniques</h2>
        <p class="mt-2 text-slate-600">Promos chantier, nouveautés énergie verte et guides pratiques.</p>
      </div>
      <form class="flex w-full max-w-md gap-2" @submit.prevent="submitted = true">
        <div class="relative flex-1">
          <Mail class="absolute left-3 top-1/2 h-4 w-4 -translate-y-1/2 text-slate-400" aria-hidden="true" />
          <input
            v-model="email"
            class="h-11 w-full rounded-md border border-slate-200 pl-10 pr-3 text-sm outline-none focus:border-energy"
            placeholder="email@exemple.be"
            type="email"
            required
          />
        </div>
        <button class="btn-primary" type="submit">S’inscrire</button>
      </form>
      <p v-if="submitted" class="text-sm font-semibold text-energy md:col-span-2">
        Inscription enregistrée pour la démo.
      </p>
    </div>
  </section>
</template>
