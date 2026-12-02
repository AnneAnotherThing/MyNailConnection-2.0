// mynailconnection.com front door (2026-12-01).
// - www sends visitors to the bare domain, the site's one address, with a 301.
// - Folder addresses ("/", "/techs/") serve their index.html, as GitHub Pages did.
//   File addresses are served exactly as written (/booking.html stays /booking.html).
// - /.well-known/ (the iOS and Android app-link files) is served from deploy/ghpages/well-known/,
//   because the asset upload leaves dot-folders out.
// - /booking serves booking.html and /techs 301s to /techs/, as GitHub Pages did.
// - Anything missing gets the site's 404 page with a real 404 status.
// - Copies on workers.dev are marked noindex so search never lists them.
// Security headers come from _headers.
export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    if (url.hostname === 'www.mynailconnection.com') {
      url.hostname = 'mynailconnection.com';
      return Response.redirect(url.toString(), 301);
    }
    const asset = new URL(url);
    if (asset.pathname.startsWith('/.well-known/')) asset.pathname = asset.pathname.replace('/.well-known/', '/well-known/');
    if (asset.pathname.endsWith('/')) asset.pathname += 'index.html';
    let res = await env.ASSETS.fetch(new Request(asset, request));
    // GitHub Pages parity: /booking serves booking.html, /techs 301s to /techs/.
    if (res.status === 404 && !/\.[a-z0-9]+$/i.test(asset.pathname)) {
      const html = await env.ASSETS.fetch(new Request(new URL(asset.pathname + '.html', url), request));
      if (html.ok) res = html;
      else {
        const dir = await env.ASSETS.fetch(new Request(new URL(asset.pathname + '/index.html', url), request));
        if (dir.ok) { url.pathname += '/'; return Response.redirect(url.toString(), 301); }
      }
    }
    // Zips over Cloudflare's 25 MiB limit are uploaded in parts (deploy/split-large.sh); join them here.
    if (res.status === 404 && asset.pathname.endsWith('.zip')) {
      const part = n => env.ASSETS.fetch(new Request(new URL(asset.pathname + '.part-a' + n, url)));
      const first = await part('a');
      if (first.ok) {
        const { readable, writable } = new TransformStream();
        if (request.method !== 'HEAD') {
          ctx.waitUntil((async () => {
            try {
              for (let next = first, i = 0; next.ok; next = await part('abcdefghij'[++i])) {
                await next.body.pipeTo(writable, { preventClose: true });
              }
              await writable.close();
            } catch (e) { await writable.abort(e).catch(() => {}); }
          })());
        }
        const headers = new Headers(first.headers);
        for (const h of ['ETag', 'Content-Length', 'Accept-Ranges', 'CF-Cache-Status']) headers.delete(h);
        headers.set('Content-Type', 'application/zip');
        res = new Response(request.method === 'HEAD' ? null : readable, { status: 200, headers });
      }
    }
    if (res.status === 404) {
      const nf = await env.ASSETS.fetch(new Request(new URL('/404.html', url), request));
      res = new Response(nf.body, { status: 404, headers: nf.headers });
    } else if (url.pathname === '/.well-known/apple-app-site-association') {
      res = new Response(res.body, res);
      res.headers.set('Content-Type', 'application/json');
    }
    if (url.hostname.endsWith('.workers.dev')) {
      res = new Response(res.body, res);
      res.headers.set('X-Robots-Tag', 'noindex');
    }
    return res;
  }
};
