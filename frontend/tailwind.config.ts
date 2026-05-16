import type { Config } from 'tailwindcss'

export default {
  content: [
    './components/**/*.{vue,js,ts}',
    './layouts/**/*.vue',
    './pages/**/*.vue',
    './app.vue'
  ],
  theme: {
    extend: {
      colors: {
        energy: '#159A64',
        night: '#12324A',
        promo: '#FFD84D',
        mist: '#F5F7F8',
        ink: '#1F2933'
      },
      boxShadow: {
        soft: '0 14px 40px rgba(18, 50, 74, 0.10)'
      }
    }
  },
  plugins: []
} satisfies Config
