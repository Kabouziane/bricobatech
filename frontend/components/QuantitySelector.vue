<script setup lang="ts">
import { Minus, Plus } from 'lucide-vue-next'

const model = defineModel<number>({ default: 1 })

const increment = () => {
  model.value += 1
}

const decrement = () => {
  model.value = Math.max(1, model.value - 1)
}
</script>

<template>
  <div class="inline-grid grid-cols-[2.5rem_3rem_2.5rem] overflow-hidden rounded-md border border-slate-200">
    <button class="grid h-10 place-items-center hover:bg-mist" type="button" @click="decrement">
      <Minus class="h-4 w-4" aria-hidden="true" />
      <span class="sr-only">Diminuer la quantité</span>
    </button>
    <input
      v-model.number="model"
      class="h-10 w-full border-x border-slate-200 text-center text-sm font-semibold outline-none"
      min="1"
      type="number"
    />
    <button class="grid h-10 place-items-center hover:bg-mist" type="button" @click="increment">
      <Plus class="h-4 w-4" aria-hidden="true" />
      <span class="sr-only">Augmenter la quantité</span>
    </button>
  </div>
</template>
