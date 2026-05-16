export interface Category {
  id: number
  name: string
  slug: string
  parent?: number | null
  description: string
  image?: string
  children?: Category[]
  product_count?: number
}

export interface Brand {
  id: number
  name: string
  slug: string
  description?: string
}

export interface Product {
  id: number
  name: string
  slug: string
  sku: string
  category: Category
  brand: Brand
  short_description: string
  description?: string
  price_excl_vat: string
  price_incl_vat: string
  vat_rate: string
  old_price_incl_vat?: string | null
  discount_percent?: number | null
  stock: number
  availability_status: 'in_stock' | 'low_stock' | 'out_of_stock' | 'on_order'
  pickup_available: boolean
  delivery_available: boolean
  delivery_delay: string
  technical_specs?: Record<string, string>
  tags: string[]
  image?: string
  rating_average: string
  review_count: number
  is_featured: boolean
  is_promo: boolean
  is_green_energy: boolean
  is_grant_eligible: boolean
  weight: string
  dimensions: string
  warranty: string
}

export interface Paginated<T> {
  count: number
  next: string | null
  previous: string | null
  results: T[]
}

export interface StoreInfo {
  id: number
  name: string
  address: string
  city: string
  postal_code: string
  country: string
  phone: string
  email: string
  latitude?: string
  longitude?: string
  opening_hours: Record<string, string>
}

export interface BlogPost {
  id: number
  title: string
  slug: string
  excerpt: string
  content?: string
  cover_image?: string
  category: string
  tags: string[]
  published_at: string
  related_products?: Product[]
}

export interface CartItem {
  id: number
  product: Product
  quantity: number
  unit_price: string
  total: string
}

export interface Cart {
  id: number
  items: CartItem[]
  subtotal: string
  vat_total: string
  total: string
}
