// sitemap.ts
import type { MetadataRoute } from 'next'
import { SITE_URL, API } from '@/lib/seo'

export const dynamic = 'force-dynamic'                     // build at request time, not at deploy time when Render may be asleep

async function fetchAll(path: string) {
  const out: any[] = []
  let url: string | null = `${API}${path}`
  while (url) {                                            // DRF paginates: follow "next" or you only get page 1
    const res = await fetch(url)
    if (!res.ok) throw new Error(`sitemap fetch failed: ${res.status}`)  // a 5xx makes Google retry, which beats publishing a sitemap missing every product
    const data = await res.json()
    out.push(...(Array.isArray(data) ? data : data.results))
    url = Array.isArray(data) ? null : data.next
  }
  return out
}

export default async function sitemap(): Promise<MetadataRoute.Sitemap> {
  const pages = ['', '/shop', '/fundraising', '/contact'].map(p => ({
    url: `${SITE_URL}${p}`, changeFrequency: 'weekly' as const, priority: p === '' ? 1 : 0.8,
  }))
  const products = (await fetchAll('/products/')).map(p => ({
    url: `${SITE_URL}/product/${p.slug}`,                  // match your real product route
    lastModified: p.updated_at ? new Date(p.updated_at) : undefined,
    changeFrequency: 'weekly' as const, priority: 0.7,
  }))
  return [...pages, ...products]
}