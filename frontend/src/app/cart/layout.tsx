import type { Metadata } from 'next'
import { SITE_URL, SITE_NAME } from '@/lib/seo'

export const metadata: Metadata = {
  metadataBase: new URL(SITE_URL),                         // turns relative URLs below into absolute ones
  title: { default: 'GoodNews Merch | Christian T-Shirts, Hoodies & Sweatshirts in Nigeria',
           template: '%s | GoodNews Merch' },              // child pages only supply the first part
  description: 'Faith-inspired T-shirts, hoodies and sweatshirts with delivery across Nigeria. Wear your faith with GoodNews Merch.',
  openGraph: { type: 'website', siteName: SITE_NAME, locale: 'en_NG', images: ['/og-default.jpg'] },
  twitter: { card: 'summary_large_image' },
}