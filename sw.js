const CACHE='iti-fast-food-bala-v27-26';
const FILES=['./','./index.html','./owner.html','./kitchen.html','./manifest.webmanifest','./owner-photo.jpg','./hero-chef.png','./app-icon-192.png','./app-icon-512.png','./favicon.png',
'./veg-chowmin.jpg','./egg-chowmin.jpg','./double-egg-chowmin.jpg','./chicken-chowmin.jpg','./egg-roll.jpg','./double-egg-roll.jpg','./chicken-roll.jpg','./chicken-pakoda.jpg','./chat.jpg','./egg-chat.jpg'];
self.addEventListener('install',event=>event.waitUntil(caches.open(CACHE).then(cache=>cache.addAll(FILES)).then(()=>self.skipWaiting())));
self.addEventListener('activate',event=>event.waitUntil(caches.keys().then(keys=>Promise.all(keys.filter(key=>key!==CACHE).map(key=>caches.delete(key)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',event=>{if(event.request.method!=='GET')return;event.respondWith(caches.match(event.request).then(cached=>cached||fetch(event.request).then(response=>{if(response.ok&&new URL(event.request.url).origin===self.location.origin){const copy=response.clone();caches.open(CACHE).then(cache=>cache.put(event.request,copy));}return response;})));});
