// Generado por armar.py: no editar a mano.
// Precachea el apunte completo. La version del cache sale del hash del
// contenido: el archivo solo cambia cuando cambia algo, y ahi el navegador
// reinstala el service worker y renueva el cache en la visita siguiente.
const CACHE = 'espina-distribuidos-319299b724a7';
const ARCHIVOS = [
  "./",
  "./index.html",
  "./manifest.webmanifest",
  "./icon.svg",
  "./icon-192.png",
  "./icon-512.png",
  "./apple-touch-icon.png",
  "./img/clase-01_at-least-once.svg",
  "./img/clase-01_fallas-rpc-no-response.svg",
  "./img/clase-01_idempotencia.svg",
  "./img/clase-01_load-balancer.svg",
  "./img/clase-01_multiprocesador-vs-distribuido.svg",
  "./img/clase-01_rpc-stubs.svg",
  "./img/clase-02_flujo-map-reduce.svg",
  "./img/clase-02_shuffle-mappers-reducers.svg",
  "./img/clase-03_chain-replication.svg",
  "./img/clase-03_clientes-sin-orden.svg",
  "./img/clase-04_arquitectura-gfs.svg",
  "./img/clase-04_flujo-de-escritura.svg",
  "./img/clase-04_split-brain.svg",
  "./img/final-linealizabilidad-historias.png",
  "./img/final-raft-figura7.png"
];

self.addEventListener('install', (e) => {
  e.waitUntil(caches.open(CACHE)
    .then((c) => c.addAll(ARCHIVOS))
    .then(() => self.skipWaiting()));
});

self.addEventListener('activate', (e) => {
  // El CacheStorage es por origen, no por scope: se borran solo los caches
  // viejos de ESTA materia, sin pisar los de los otros apuntes.
  e.waitUntil(caches.keys()
    .then((claves) => Promise.all(claves
      .filter((k) => k.startsWith('espina-distribuidos-') && k !== CACHE)
      .map((k) => caches.delete(k))))
    .then(() => self.clients.claim()));
});

self.addEventListener('fetch', (e) => {
  if (e.request.method !== 'GET') return;
  e.respondWith(caches.match(e.request, { ignoreSearch: true })
    .then((r) => r || fetch(e.request)));
});
