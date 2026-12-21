// RFeX GIS Community Edition web app service worker: offline app-shell caching (zero external trackers).
//
// Template populated by `cargo xtask web-pwa dist/web` after `trunk build`.

const VERSION = "__VERSION__";
const SHELL = __SHELL__;
const EXTRA = [];

const PREFIX = "rfex-gis-" + self.registration.scope + "-";
const CACHE = PREFIX + VERSION;

const urlOf = (path) => new URL(path, self.registration.scope).href;
const PAGE = urlOf("index.html");
const PAGE_TIMEOUT_MS = 4000;
const CACHED = new Set(SHELL.concat(EXTRA).map(urlOf));

self.addEventListener("install", (event) => {
  event.waitUntil(
    caches.open(CACHE).then(async (cache) => {
      await cache.addAll(SHELL.map((p) => new Request(urlOf(p), { cache: "reload" })));
      await Promise.all(
        EXTRA.map((p) => cache.add(new Request(urlOf(p), { cache: "reload" })).catch(() => {})),
      );
    }),
  );
});

self.addEventListener("activate", (event) => {
  event.waitUntil(
    caches
      .keys()
      .then((keys) => Promise.all(keys.filter((k) => k.startsWith(PREFIX) && k !== CACHE).map((k) => caches.delete(k))))
      .then(() => self.clients.claim()),
  );
});

self.addEventListener("message", (event) => {
  if (event.data && event.data.type === "rustgis-update") self.skipWaiting();
});

self.addEventListener("fetch", (event) => {
  const req = event.request;
  if (req.method !== "GET") return;
  if (req.mode === "navigate") {
    const page = req.url.split(/[?#]/)[0];
    if (page !== self.registration.scope && page !== PAGE) return;
    const cached = () => caches.match(PAGE, { cacheName: CACHE });
    event.respondWith(
      new Promise((resolve) => {
        let done = false;
        const finish = (resp) => {
          if (!done && resp) {
            done = true;
            resolve(resp);
          }
        };
        const timer = setTimeout(() => cached().then(finish), PAGE_TIMEOUT_MS);
        fetch(req).then(
          (resp) => {
            clearTimeout(timer);
            finish(resp);
          },
          () => {
            clearTimeout(timer);
            cached().then((hit) => finish(hit || Response.error()));
          },
        );
      }),
    );
    return;
  }
  const key = req.url.split("#")[0];
  if (!CACHED.has(key)) return;
  event.respondWith(caches.match(key, { cacheName: CACHE }).then((hit) => hit || fetch(req)));
});
