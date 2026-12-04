import type { Metadata } from 'next'
import { Suspense } from 'react'
import ShopClient from './ShopClient'

export const metadata: Metadata = {
  title: 'Shop Christian T-Shirts, Hoodies & Sweatshirts',
  description: 'Browse faith-inspired T-shirts, hoodies and sweatshirts. Delivery across Nigeria.',
  alternates: { canonical: '/shop' },
}

export default function ShopPage() {
  // Suspense is required here if ShopClient uses useSearchParams, or the production build errors
  return (
    <Suspense>
      <ShopClient />
    </Suspense>
  )
}