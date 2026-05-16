import { mount } from '@vue/test-utils'
import { describe, expect, it } from 'vitest'
import PriceDisplay from '../components/PriceDisplay.vue'

describe('PriceDisplay', () => {
  it('formats the TVAC price in euros', () => {
    const wrapper = mount(PriceDisplay, {
      props: {
        price: '129.90',
        oldPrice: '159.90'
      }
    })

    expect(wrapper.text()).toContain('129,90')
    expect(wrapper.text()).toContain('159,90')
    expect(wrapper.text()).toContain('TVAC')
  })
})
