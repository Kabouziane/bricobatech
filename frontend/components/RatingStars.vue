<script setup lang="ts">
import { Star } from 'lucide-vue-next'

const props = defineProps<{
  rating: string | number
  count?: number
}>()

const value = computed(() => Math.round(Number(props.rating)))
</script>

<template>
  <div class="flex items-center gap-1 text-sm text-slate-600">
    <div class="flex text-amber-400">
      <Star
        v-for="index in 5"
        :key="index"
        class="h-4 w-4"
        :fill="index <= value ? 'currentColor' : 'none'"
        aria-hidden="true"
      />
    </div>
    <span v-if="count !== undefined">({{ count }})</span>
  </div>
</template>
