import type { Metadata } from 'next'
import './globals.css'
import Navbar from '@/components/layout/Navbar'
import Footer from '@/components/layout/Footer'
import Providers from './providers'
import { SITE_URL, SITE_NAME } from '@/lib/seo'

export const metadata: Metadata = {
  metadataBase: new URL(SITE_URL),                         // turns relative URLs below into absolute ones
  title: { default: 'GoodNews Merch | Christian T-Shirts, Hoodies & Sweatshirts in Nigeria',
           template: '%s | GoodNews Merch' },              // child pages only supply the first part
  description: 'Faith-inspired T-shirts, hoodies and sweatshirts with delivery across Nigeria. Wear your faith with GoodNews Merch.',
  openGraph: { type: 'website', siteName: SITE_NAME, locale: 'en_NG', images: ['/og-default.jpg'] },
  twitter: { card: 'summary_large_image' },
}

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" data-scroll-behavior="smooth" suppressHydrationWarning>
      <head>
        <link rel="preconnect" href="https://fonts.googleapis.com" />
        <link rel="preconnect" href="https://fonts.gstatic.com" crossOrigin="" />
        <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap"
          rel="stylesheet" />
      </head>
      <body className="min-h-screen flex flex-col" suppressHydrationWarning>
        <Providers>
          <Navbar />
          <main className="flex-1">{children}</main>
          <Footer />
        </Providers>
      </body>
    </html>
  )
}