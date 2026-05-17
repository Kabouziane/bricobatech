import type { BlogPost, Cart, Category, Paginated, Product, StoreInfo } from '~/types/api'

type Query = Record<string, string | number | boolean | undefined | null>

export const unwrapResults = <T>(payload: Paginated<T> | T[] | null | undefined): T[] => {
  if (!payload) return []
  return Array.isArray(payload) ? payload : payload.results
}

export const useApi = () => {
  const config = useRuntimeConfig()
  const baseURL = import.meta.server ? config.apiBaseInternal : config.public.apiBase

  const apiFetch = <T>(path: string, options: Parameters<typeof $fetch>[1] = {}) =>
    $fetch<T>(path, {
      baseURL,
      credentials: 'include',
      ...options
    })

  const useApiFetch = <T>(path: string, query?: Query) =>
    useFetch<T>(path, {
      baseURL,
      query,
      credentials: 'include'
    })

  return {
    apiFetch,
    useApiFetch,
    getCategories: () => useApiFetch<Paginated<Category>>('/categories/'),
    getProducts: (query?: Query) => useApiFetch<Paginated<Product>>('/products/', query),
    getProduct: (slug: string) => useApiFetch<Product>(`/products/${slug}/`),
    getPromos: () => useApiFetch<Paginated<Product>>('/products/promos/'),
    getFeatured: () => useApiFetch<Paginated<Product>>('/products/featured/'),
    getGreenEnergy: () => useApiFetch<Paginated<Product>>('/products/green-energy/'),
    search: (q: string) => useApiFetch<{ q: string; results: Product[] }>('/search/', { q }),
    getStore: () => useApiFetch<StoreInfo>('/store/'),
    getBlog: () => useApiFetch<Paginated<BlogPost>>('/blog/'),
    getPost: (slug: string) => useApiFetch<BlogPost>(`/blog/${slug}/`),
    getCart: () => apiFetch<Cart>('/cart/'),
    addCartItem: (product_slug: string, quantity = 1) =>
      apiFetch<Cart>('/cart/items/', { method: 'POST', body: { product_slug, quantity } }),
    updateCartItem: (id: number, quantity: number) =>
      apiFetch<Cart>(`/cart/items/${id}/`, { method: 'PATCH', body: { quantity } }),
    removeCartItem: (id: number) => apiFetch<Cart>(`/cart/items/${id}/`, { method: 'DELETE' }),
    createOrder: (body: Record<string, unknown>) =>
      apiFetch('/orders/', { method: 'POST', body })
  }
}
