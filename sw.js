// Cierre: borra las copias sin internet que la app guardó en cada celular y se desinstala.
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil((async () => {
  for (const k of await caches.keys()) if (k.startsWith('bancos-')) await caches.delete(k);
  await self.clients.claim();
  const ventanas = await self.clients.matchAll({ type: 'window' });
  await self.registration.unregister();
  await Promise.all(ventanas.map(v => v.navigate(v.url).catch(() => {})));
})()));
