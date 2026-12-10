# Objava stranice (Cloudflare)

- Objavljuje se mapa `site/` s ove grane. Cloudflare je povezan s GitHubom i sam objavi svaku novu verziju.
- `site/` se ne uređuje ručno: izvor je `dizajn/futur` na grani dizajna. Nova verzija: `sh objava/pripremi.sh`, zatim commit i push.
- `objava/_headers`: dok stranica nije službeno objavljena, ima `noindex`. Na dan objave obrisati.
