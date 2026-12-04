export const SITE_URL = 'https://goodnewsmerch.store'
export const SITE_NAME = 'GoodNews Merch'
export const API = process.env.NEXT_PUBLIC_API_URL!       // e.g. https://api.goodnewsmerch.store/api

// WhatsApp, Facebook and X expect a 1200×630 JPG. Cloudinary can crop one from any product photo.
export const ogImage = (url?: string) =>
  url?.includes('/upload/')
    ? url.replace('/upload/', '/upload/c_fill,w_1200,h_630,q_auto,f_jpg/')
    : url ?? `${SITE_URL}/og-default.jpg`                  // put a 1200×630 logo card at public/og-default.jpg