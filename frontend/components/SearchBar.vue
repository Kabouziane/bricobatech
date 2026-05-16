<script setup lang="ts">
import { Search } from 'lucide-vue-next'

const router = useRouter()
const route = useRoute()
const q = ref(String(route.query.q || ''))

const submit = () => {
  router.push({ path: '/recherche', query: { q: q.value } })
}
</script>

<template>
  <form class="relative w-full" role="search" @submit.prevent="submit">
    <Search class="pointer-events-none absolute left-3 top-1/2 h-5 w-5 -translate-y-1/2 text-slate-400" />
    <input
      v-model="q"
      class="h-11 w-full rounded-md border border-slate-200 bg-white pl-10 pr-24 text-sm outline-none ring-energy/20 transition placeholder:text-slate-400 focus:border-energy focus:ring-4"
      placeholder="Rechercher pompe à chaleur, ciment, outillage..."
      type="search"
    />
    <button class="absolute right-1 top-1 h-9 rounded-md bg-night px-4 text-sm font-semibold text-white" type="submit">
      Chercher
    </button>
  </form>
</template>
