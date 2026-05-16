export default defineEventHandler((event) => {
  setHeader(event, 'content-type', 'application/xml')
  const base = 'https://bricobatech.be'
  const paths = [
    '/',
    '/promos',
    '/categories',
    '/energie-verte',
    '/pompes-a-chaleur',
    '/chaudieres',
    '/boilers-thermodynamiques',
    '/magasin',
    '/conseils',
    '/contact',
    '/conditions-generales',
    '/politique-confidentialite'
  ]
  return `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
${paths.map((path) => `<url><loc>${base}${path}</loc></url>`).join('\n')}
</urlset>`
})
