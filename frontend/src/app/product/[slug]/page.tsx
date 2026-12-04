// src/app/product/[slug]/page.tsx  (server component, see the warning below)
import type { Metadata } from 'next'
import { notFound } from 'next/navigation'
import { SITE_URL, API, ogImage } from '@/lib/seo'

type Props = { params: Promise<{ slug: string }> }        // Next 15+: params is a Promise

async function getProduct(slug: string) {
  const res = await fetch(`${API}/products/${slug}/`)     // match your real endpoint
  if (res.status === 404) return null
  if (!res.ok) throw new Error('API error')               // a Render hiccup must NOT look like "page gone" to Google
  return res.json()
}

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const { slug } = await params
  const p = await getProduct(slug)                        // Next memoizes identical fetches per request, so no double API hit
  if (!p) return { title: 'Product not found', robots: { index: false } }
  const description = (p.description || `Shop ${p.name} at GoodNews Merch. Delivery across Nigeria.`)
    .replace(/\s+/g, ' ').slice(0, 155)
  const img = ogImage(p.image)                            // use your real first-image field
  return {
    title: p.name, description,
    alternates: { canonical: `/product/${slug}` },        // per-page canonical
    openGraph: { title: p.name, description, url: `/product/${slug}`, images: [{ url: img, width: 1200, height: 630 }] },
    twitter: { card: 'summary_large_image', images: [img] },
  }
}

export default async function ProductPage({ params }: Props) {
  const { slug } = await params
  const p = await getProduct(slug)
  if (!p) notFound()                                      // real 404 status, not a 200 "not found" page

  const jsonLd = {
    '@context': 'https://schema.org', '@type': 'Product',
    name: p.name, description: p.description, sku: p.sku ?? String(p.id),
    image: [ogImage(p.image)],
    brand: { '@type': 'Brand', name: 'GoodNews Merch' },
    offers: { '@type': 'Offer', url: `${SITE_URL}/product/${slug}`, priceCurrency: 'NGN',
      price: Number(p.price).toFixed(2),
      availability: p.in_stock ? 'https://schema.org/InStock' : 'https://schema.org/OutOfStock',
      itemCondition: 'https://schema.org/NewCondition' },
  }
  return (
    <>
      <script type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLd).replace(/</g, '\\u003c') }} />  {/* escape "<" so a product description can't inject HTML */}
      {/* your existing product UI */}
    </>
  )
}