import { defineStore } from 'pinia'
import type { Cart, Product } from '~/types/api'

export const useCartStore = defineStore('cart', {
  state: () => ({
    cart: null as Cart | null,
    isOpen: false,
    pending: false
  }),
  getters: {
    items: (state) => state.cart?.items ?? [],
    count: (state) => state.cart?.items.reduce((sum, item) => sum + item.quantity, 0) ?? 0,
    total: (state) => Number(state.cart?.total ?? 0),
    vatTotal: (state) => Number(state.cart?.vat_total ?? 0)
  },
  actions: {
    async load() {
      const api = useApi()
      this.cart = await api.getCart()
    },
    async add(product: Product, quantity = 1) {
      const api = useApi()
      this.pending = true
      try {
        this.cart = await api.addCartItem(product.slug, quantity)
        this.isOpen = true
      } finally {
        this.pending = false
      }
    },
    async update(id: number, quantity: number) {
      const api = useApi()
      this.cart = await api.updateCartItem(id, quantity)
    },
    async remove(id: number) {
      const api = useApi()
      this.cart = await api.removeCartItem(id)
    }
  }
})
