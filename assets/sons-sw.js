// Garde les pages des séances pour les rouvrir sans réseau. Le réseau d'abord, trois secondes au
// plus ; sinon la copie. Une page absente de la copie passe sans être touchée.
const ATTENTE = 3000

self.addEventListener('install', () => self.skipWaiting())
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()))

self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET' || new URL(e.request.url).origin !== location.origin) return
  e.respondWith(repondre(e.request))
})

async function repondre(requete) {
  const copie = await caches.match(requete, { ignoreSearch: true })
  const reseau = fetch(requete)
  if (!copie) return reseau
  const delai = new Promise(ok => setTimeout(ok, ATTENTE, copie))
  return Promise.race([reseau.then(r => (r.ok ? r : copie), () => copie), delai])
}
