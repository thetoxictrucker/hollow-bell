const CACHE_NAME = 'hollow-bell-official-v1.0';
const CORE_ASSETS = [
  './',
  './index.html',
  './live_patch.json',
  './manifest.json',
  './sprites/logo_fambam_vegas.png',
  './sprites/hero_raccoon.png',
  './sprites/hero_ult.png',
  './sprites/enemy_hyena.png',
  './sprites/boss_raven.png'
];

self.addEventListener('install', (e) => {
  e.waitUntil(caches.open(CACHE_NAME).then((c) => c.addAll(CORE_ASSETS)));
  self.skipWaiting();
});

self.addEventListener('activate', (e) => {
  e.waitUntil(
    caches.keys().then((keys) =>
      Promise.all(keys.filter((k) => k !== CACHE_NAME).map((k) => caches.delete(k)))
    ).then(() => self.clients.claim())
  );
});

// Network-first for live_patch.json & index.html so patches land immediately when online
self.addEventListener('fetch', (e) => {
  const url = e.request.url;
  if (url.includes('live_patch.json') || url.endsWith('/') || url.includes('index.html')) {
    e.respondWith(
      fetch(e.request)
        .then((res) => {
          const copy = res.clone();
          caches.open(CACHE_NAME).then((c) => c.put(e.request, copy));
          return res;
        })
        .catch(() => caches.match(e.request))
    );
    return;
  }
  e.respondWith(caches.match(e.request).then((r) => r || fetch(e.request)));
});
