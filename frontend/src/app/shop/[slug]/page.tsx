import type { Metadata } from 'next'
import { notFound } from 'next/navigation'
import { SITE_URL, API, ogImage } from '@/lib/seo'
import ProductClient from './ProductClient'

type Props = { params: Promise<{ slug: string }> }

async function getProduct(slug: string) {
  const res = await fetch(`${API}/products/${slug}/`)
  if (res.status === 404) return null
  if (!res.ok) throw new Error('API error')          // an API hiccup must never look like "page gone" to Google
  return res.json()
}

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const { slug } = await params
  const p = await getProduct(slug)
  if (!p) return { title: 'Product not found', robots: { index: false } }
  const title = `${p.product_name} – Christian ${p.category?.category_name ?? 'Apparel'}`
  const description = (p.description || `Shop ${p.product_name} at GoodNews Merch. Delivery across Nigeria.`)
    .replace(/\s+/g, ' ').slice(0, 155)
  const img = ogImage(p.images)                      // p.images is one Cloudinary URL string
  const url = `/shop/${slug}`
  return {
    title, description,
    alternates: { canonical: url },
    openGraph: { title, description, url, images: [{ url: img, width: 1200, height: 630 }] },
    twitter: { card: 'summary_large_image', title, description, images: [img] },
  }
}

export default async function ProductPage({ params }: Props) {
  const { slug } = await params
  const p = await getProduct(slug)
  if (!p) notFound()                                 // a real 404 status, not a 200 "not found" page

  const images = [p.images, ...(p.gallery ?? []).map((g: any) => g.image)].filter(Boolean)
  const price = Number(p.price)                      // base price = the Standard quality shown by default
  const inStock = p.is_available && p.stock > 0

  const jsonLd = {
    '@context': 'https://schema.org', '@type': 'Product',
    name: p.product_name, description: p.description, sku: String(p.id),
    category: p.category?.category_name,
    image: images,
    brand: { '@type': 'Brand', name: 'GoodNews Merch' },
    ...(p.count_review > 0 && {                      // only when real reviews exist (and are visible on the page)
      aggregateRating: { '@type': 'AggregateRating', ratingValue: p.avg_review, reviewCount: p.count_review },
    }),
    ...(Number.isFinite(price) && {                  // never publish "price: NaN": Google rejects the whole product
      offers: {
        '@type': 'Offer', url: `${SITE_URL}/shop/${slug}`, priceCurrency: 'NGN',
        price: price.toFixed(2),
        availability: inStock ? 'https://schema.org/InStock' : 'https://schema.org/OutOfStock',
        itemCondition: 'https://schema.org/NewCondition',
      },
    }),
  }
  return (
    <>
      <script type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLd).replace(/</g, '\\u003c') }} />
      <ProductClient />
    </>
  )
}