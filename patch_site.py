from pathlib import Path
from PIL import Image
import re
root=Path('/mnt/data/iti_work')
# Normalize all menu assets to true JPEGs (some files were WebP data with .jpg names).
for p in (root/'images').glob('*.jpg'):
    im=Image.open(p).convert('RGB')
    im.save(p, 'JPEG', quality=91, optimize=True, progressive=True)

p=root/'index.html'
s=p.read_text()
s=s.replace('<meta name="theme-color" content="#fff8f1">','<meta name="theme-color" content="#c90000">')
s=s.replace('href="manifest.webmanifest?v=4"','href="manifest.webmanifest?v=14"')
s=s.replace('<header><div class="brand"><img src="app-icon-192.png" alt="Oram Brother’s icon"> ITI FAST FOOD BALA</div><button class="cart-pill" onclick="document.getElementById(\'cart\').scrollIntoView({behavior:\'smooth\'})">🛒 Cart <span id="cartCount">0</span></button></header>', '<header><div class="brand"><img src="./app-icon-192.png" alt="Oram Brother’s icon"> <span>ITI FAST FOOD BALA</span></div><div class="header-actions"><a class="owner-link" href="./owner.html">👑 Owner</a><button class="cart-pill" onclick="document.getElementById(\'cart\').scrollIntoView({behavior:\'smooth\'})">🛒 Cart <span id="cartCount">0</span></button></div></header>')
# Keep local image URLs explicitly relative to the GitHub Pages project folder.
s=s.replace('image:"images/', 'image:"./images/')
s=s.replace('src="app-icon-192.png"','src="./app-icon-192.png"').replace('src="owner-photo.jpg"','src="./owner-photo.jpg"')
# Add robust image fallback behavior without touching ordering logic.
s=s.replace('src="${p.image}" alt="${p.name}" loading="lazy"', 'src="${p.image}" alt="${p.name}" loading="lazy" decoding="async" onerror="this.onerror=null;this.src=\'./images/veg-chowmin.jpg\';this.alt=\'Food photo\'"')
extra=r'''
/* ITI FAST FOOD BALA — polished red & white food-app theme */
:root{--bg:#fffafa;--panel:#fff;--gold:#e00000;--red:#d40000;--muted:#716767;--green:#16834a}
html{scroll-behavior:smooth}body{background:#fffafa;color:#241f1f;font-family:Arial,Helvetica,sans-serif}
header{position:sticky;top:0;z-index:20;background:#c90000;color:#fff;border:0;box-shadow:0 4px 16px #5b000022;padding:10px max(4%,calc((100% - 1160px)/2));}
.brand{color:#fff;font-size:clamp(14px,2.5vw,23px);letter-spacing:.2px;min-width:0}.brand img{width:46px;height:46px;border:2px solid #ffd83d}.header-actions{display:flex;align-items:center;gap:9px}.owner-link{display:inline-flex;align-items:center;justify-content:center;text-decoration:none;border-radius:30px;padding:11px 15px;background:#fff;color:#211b1b;font-weight:900;white-space:nowrap}.cart-pill{background:#fff;color:#c90000;border:2px solid #fff;padding:10px 14px;white-space:nowrap}
.welcome{max-width:1160px;margin:auto;background:#fff3ef;border:0;border-bottom:1px solid #f4d5cd;color:#302626;padding:12px 5%}.welcome strong{color:#bd1717}.welcome span{color:#655757}.welcome img{border-color:#e00000}
.loginbox{max-width:1080px;margin:12px auto!important;background:transparent;border:0;box-shadow:none;padding:0 5%}.electrician-joke{margin:0;padding:12px 15px;background:#fff6d9;border:1px dashed #e0a800;color:#342c21;border-radius:14px}.electrician-joke strong{color:#c90000}
.hero{max-width:1160px;margin:0 auto;padding:24px 5%;background:linear-gradient(115deg,#fff0e9,#fffdfb);grid-template-columns:1.05fr .95fr;gap:24px;border-radius:0 0 22px 22px}.kicker{color:#c90000}.hero h1{color:#c90000}.hero h1 span{color:#292222}.hero p{color:#5c5151}.hero img{height:300px;max-height:38vw;border:0;border-radius:20px;box-shadow:0 8px 24px #5c17171a;object-fit:cover}
main{max-width:1160px;margin:auto;padding:24px 4% 110px}.section-title{color:#c90000;font-size:27px;font-weight:1000;text-transform:uppercase}.sub{color:#716767}.products{grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}.product{background:#fff;border:1px solid #f0dcd6;border-radius:17px;padding:9px;min-height:0;box-shadow:0 4px 15px #5c171710;overflow:hidden}.food-photo{width:100%;height:clamp(112px,27vw,190px);object-fit:cover;border:0;border-radius:12px;background:#fff1eb}.product h3{color:#241f1f;text-align:center;font-size:15px;line-height:1.25;min-height:38px;margin:9px 2px 2px}.product .price{color:#c90000;text-align:center;font-size:19px;padding:4px 0 9px}.add{background:#d40000;color:#fff;border-radius:11px;padding:11px 7px;box-shadow:0 3px 7px #c9000020}.qty{justify-content:center;padding:5px}.qty button{background:#ffe2df;color:#b40000}
.cartbox,.checkout{margin-top:20px;background:#fff;border:1px solid #f0dcd6;border-radius:17px;box-shadow:0 4px 16px #5c171710}.cartrow{color:#352d2d}.total{color:#c90000}label{color:#4d4141}input,textarea,select{background:#fff!important;color:#292323!important;border:1px solid #e5cfc9!important;border-radius:10px}input[type=file]{padding:9px}.send{background:#16834a}.note,.empty{color:#756969}.loginbox h2{color:#c90000}.joke{background:#fff;border-color:#d40000;color:#292323}.joke h2{color:#c90000}.joke button,.loginbox button{background:#d40000;color:#fff}.electrician-joke strong{color:#c90000}
footer{background:#c90000;color:#fff;border-radius:22px 22px 0 0;margin-top:24px}
@media(min-width:650px){.products{grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}.product{padding:12px}.food-photo{height:175px}.product h3{font-size:17px}.hero img{height:340px}}
@media(min-width:980px){.products{grid-template-columns:repeat(5,minmax(0,1fr))}.food-photo{height:145px}}
@media(max-width:480px){header{padding:9px 3%;gap:5px}.brand{font-size:12px;gap:6px}.brand img{width:38px;height:38px}.header-actions{gap:5px}.owner-link{padding:9px 10px;font-size:12px}.cart-pill{padding:9px 10px;font-size:12px}.hero{grid-template-columns:1fr;padding:20px 5%}.hero img{height:210px;max-height:none}.products{grid-template-columns:repeat(2,minmax(0,1fr))}.product{padding:8px}.food-photo{height:125px}.product h3{font-size:14px}.add{font-size:13px}}
'''
s=s.replace('</style>',extra+'\n</style>',1)
p.write_text(s)

# Owner dashboard theme only; preserve its existing Firebase and order-management logic.
p=root/'owner.html'; s=p.read_text()
s=s.replace('<meta name="theme-color" content="#fff8f1">','<meta name="theme-color" content="#c90000">')
extra2=r'''
/* Matching red & white ITI FAST FOOD BALA theme */
:root{--bg:#fffafa;--panel:#fff;--gold:#c90000;--green:#16834a;--red:#c90000}
body{background:#fffafa;color:#292323}main{max-width:900px}.card{background:#fff;border:1px solid #f0dcd6;box-shadow:0 5px 18px #5b2b160d}h1,h2{color:#c90000}.owner-welcome{background:linear-gradient(100deg,#fff0e8,#fffaf6);border:1px solid #f1d9ce}.owner-welcome img{border-color:#d40000}.owner-welcome strong{color:#bd1717}.owner-welcome small,.muted{color:#716767}input,select,textarea{background:#fff!important;color:#292323!important;border:1px solid #e5cfc4!important}button,.share{background:#16834a;color:#fff}.gold{background:#ffe2df;color:#a52e25}.red{background:#c90000;color:#fff}.row,.order{border-bottom:1px solid #f1e5df}.pill{color:#c90000}.error{color:#c90000}.success{color:#16834a}a{color:#c90000}
'''
s=s.replace('</style>',extra2+'\n</style>',1)
p.write_text(s)

# Force a fresh offline cache and precache every menu image after deployment.
sw="""const CACHE='iti-fast-food-bala-v14';
const FILES=['./','./index.html','./owner.html','./manifest.webmanifest','./owner-photo.jpg','./app-icon-192.png','./app-icon-512.png','./favicon.png',
'./images/veg-chowmin.jpg','./images/egg-chowmin.jpg','./images/double-egg-chowmin.jpg','./images/chicken-chowmin.jpg','./images/egg-roll.jpg','./images/double-egg-roll.jpg','./images/chicken-roll.jpg','./images/chicken-pakoda.jpg','./images/chat.jpg','./images/egg-chat.jpg'];
self.addEventListener('install',event=>event.waitUntil(caches.open(CACHE).then(cache=>cache.addAll(FILES)).then(()=>self.skipWaiting())));
self.addEventListener('activate',event=>event.waitUntil(caches.keys().then(keys=>Promise.all(keys.filter(key=>key!==CACHE).map(key=>caches.delete(key)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',event=>{if(event.request.method!=='GET')return;event.respondWith(caches.match(event.request).then(cached=>cached||fetch(event.request).then(response=>{if(response.ok&&new URL(event.request.url).origin===self.location.origin){const copy=response.clone();caches.open(CACHE).then(cache=>cache.put(event.request,copy));}return response;})));});
"""
(root/'sw.js').write_text(sw)
# manifest version/cache refresh
mp=root/'manifest.webmanifest'; m=mp.read_text().replace('"start_url": "./index.html?v=5"','"start_url": "./index.html?v=14"').replace('"background_color": "#fff8f1"','"background_color": "#fffafa"').replace('"theme_color": "#fff8f1"','"theme_color": "#c90000"'); mp.write_text(m)
