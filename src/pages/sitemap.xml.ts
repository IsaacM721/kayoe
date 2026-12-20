// /sitemap.xml for Google Search Console: every public page, at the address Cloudflare Pages serves it (with a trailing slash).
// /confirmacion is left out on purpose (it only makes sense after a booking).
import type { APIRoute } from 'astro';
import { tours } from '@/data/tours';

const SITE = 'https://kayoeexcursiones.com';
const PAGES = ['/', '/excursiones/', '/servicios/', '/nosotros/', '/blog/', '/contacto/', '/reservar/', '/politicas/'];

export const GET: APIRoute = () => {
  const urls = [...PAGES, ...tours.map((t) => `/excursiones/${t.slug}/`)];
  const body = `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
${urls.map((u) => `  <url><loc>${SITE}${u}</loc></url>`).join('\n')}
</urlset>
`;
  return new Response(body, { headers: { 'Content-Type': 'application/xml; charset=utf-8' } });
};
