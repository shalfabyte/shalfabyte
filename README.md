# ShalfaByte — site for shalfabyte.github.io/shalfabyte

A single static site, no build step, no JavaScript. Arabic at `/`, English at `/en/`.
Nothing here is published yet.

## Files

```
index.html            Arabic page (default, lang=ar dir=rtl)
en/index.html         English page (lang=en dir=ltr)
assets/style.css      all styles
assets/shots/*.jpg    app screenshots used on the page (540x960, from the app's listing)
assets/icon.png       app icon (76x76)
assets/favicon.svg    site icon (source)
assets/favicon.ico    icon for browsers and search results (16/32/48)
assets/favicon-48.png, favicon-96.png, favicon-192.png
assets/apple-touch-icon.png  (180x180)
assets/og.jpg         link preview image (1200x630)
assets/fonts/*.woff2  IBM Plex Sans Arabic (OFL), self-hosted, 4 weights
sitemap.xml           both URLs with hreflang alternates
robots.txt            allows everything, points at the sitemap
.nojekyll             stops GitHub Pages from running Jekyll
_build/og.html        source used to render assets/og.jpg (not linked from the site)
```

## Brand rule

The name is **ShalfaByte**, Latin script only, including inside the Arabic page.
Never transliterate it into Arabic letters, and never write it as two words.

## Publishing (when he approves)

The site is a plain GitHub Pages project site: repo `shalfabyte` under the account `shalfabyte`,
served at `https://shalfabyte.github.io/shalfabyte/`. That is the address the absolute URLs in the
pages point at.

1. Create a public repo named `shalfabyte` under the `shalfabyte` account (done).
2. Upload everything except `_build/` (keep the folder, it just does not need to be public).
3. Settings → Pages → Source: Deploy from a branch → `main` / `/ (root)` → Save.
4. Open `https://shalfabyte.github.io/shalfabyte/` and `https://shalfabyte.github.io/shalfabyte/en/`.
5. In Google Search Console: add `https://shalfabyte.github.io/shalfabyte/` as a URL-prefix property,
   verify, submit `https://shalfabyte.github.io/shalfabyte/sitemap.xml`, and use URL Inspection →
   Request indexing on both pages.

If a domain is bought later, the host string changes in
`index.html`, `en/index.html`, `sitemap.xml` and `robots.txt`, plus a `CNAME` file at the root.

## Things to update before or after publishing

- **Host in absolute URLs**: `index.html`, `en/index.html`, `sitemap.xml` and `robots.txt` all say
  `https://shalfabyte.github.io/shalfabyte` (canonical, hreflang, `og:url`, `og:image`, JSON-LD `@id`s). If the site
  goes live anywhere else first, replace that string in all four files, or the link preview image
  will not load.
- **Version number**: not printed anywhere on the page on purpose, so it cannot go stale.
- **Screenshots**: `assets/shots/*.jpg` are the four screens from the app's listing. Replacing them
  with fresh captures of the current build keeps the page honest.
- **Softonic link**: `https://qblh-almslm.softonic-ar.com/android` is used in the footer and in the
  structured data. If the listing moves, change it in `index.html` and `en/index.html` (footer +
  JSON-LD `sameAs`).
- **GitHub and blog links**: the footer and JSON-LD point at `https://github.com/shalfabyte` and
  `https://shalfabyte.blogspot.com/`. Those are the accounts as they exist today; if they are renamed,
  update both pages.
- **Email**: `shalfabyte@gmail.com` appears in the "قيد البناء" section and the footer of both pages.
  The address has to be live before the page is, or the contact link bounces.
- **Year**: the footer says 2026.

## Local preview

```
python3 -m http.server 8099
# http://127.0.0.1:8099/      Arabic
# http://127.0.0.1:8099/en/   English
```
