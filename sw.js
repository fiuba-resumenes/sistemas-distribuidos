// Service worker de reemplazo: no lo arma el motor, no editar.
//
// Hasta diciembre de 2026 el apunte de Roca vivia en la raiz (y su resumen en
// resumen/), con un service worker que servia todo desde su cache. El apunte
// se mudo a roca/ y la raiz paso a ser el selector de catedra. Este archivo
// reemplaza a aquel service worker: el navegador lo detecta en la proxima
// visita, borra los caches viejos ("distribuidos-*") y se desregistra. No
// cachea nada ni intercepta pedidos.
//
// No recarga las pestanas abiertas: hacerlo con la URL que tenian al activarse
// pisaba la navegacion que el usuario ya habia empezado (por ejemplo, el clic
// en "Roca" lo devolvia al selector).
self.addEventListener('install', () => self.skipWaiting());

self.addEventListener('activate', (e) => {
  e.waitUntil(caches.keys()
    .then((claves) => Promise.all(claves
      .filter((k) => k.startsWith('distribuidos-'))
      .map((k) => caches.delete(k))))
    .then(() => self.registration.unregister()));
});
