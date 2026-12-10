# Objava stranice (Cloudflare)

- Objavljuje se mapa `site/` s ove grane. Cloudflare je povezan s GitHubom i sam objavi svaku novu verziju.
- `site/` se ne uređuje ručno: izvor je `dizajn/futur` na grani dizajna. Nova verzija: `sh objava/pripremi.sh`, zatim commit i push.
- `objava/_headers`: bez noindex od službene objave (2026-12-10). `objava/dovrsi.py`: lokalni fontovi, SEO (naslovi, opisi, JSON-LD), Pravila privatnosti (`objava/pravila-privatnosti.html`), 404, sitemap. `objava/obrasci.py`: Web3Forms.
