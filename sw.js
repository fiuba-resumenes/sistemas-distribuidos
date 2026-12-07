// Service worker de reemplazo de la raiz: no lo arma el motor, no editar.
//
// Hasta diciembre de 2026 el apunte de Roca vivia en la raiz, con un service
// worker que servia todo desde su cache. El apunte se mudo a roca/ y la raiz
// paso a ser el selector de catedra. Este archivo reemplaza a aquel service
// worker: el navegador lo detecta en la proxima visita, borra los caches
// viejos ("distribuidos-*"), se desregistra y recarga las pestanas abiertas,
// que ya cargan la pagina nueva desde la red. No cachea nada.
self.addEventListener('install', () => self.skipWaiting());

self.addEventListener('activate', (e) => {
  e.waitUntil(caches.keys()
    .then((claves) => Promise.all(claves
      .filter((k) => k.startsWith('distribuidos-'))
      .map((k) => caches.delete(k))))
    .then(() => self.registration.unregister())
    .then(() => self.clients.matchAll({ type: 'window' }))
    .then((pestanas) => pestanas.forEach((p) => p.navigate(p.url))));
});
