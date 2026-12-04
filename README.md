# widgets-public

Public pages for Appfine apps, served with GitHub Pages:

- Daykit site: https://apgesto.github.io/widgets-public/daykit/ (also `/daykit/es/`, `/daykit/ru/`)
- Daykit privacy policy: https://apgesto.github.io/widgets-public/daykit/privacy-policy/
- Daykit third-party notices: https://apgesto.github.io/widgets-public/daykit/third-party-notices/ (full texts: daykit/ThirdPartyNotices.txt)
- For search engines and AI agents: `sitemap.xml`, `llms.txt`

## Editing the Daykit site

The pages `daykit/index.html`, `daykit/es/index.html`, `daykit/ru/index.html`, `sitemap.xml` and `llms.txt`
are generated. Edit the texts in `_daykit_src/build.py` (Jekyll does not publish folders starting with `_`), then run:

```
python3 _daykit_src/build.py   # pages, sitemap.xml, llms.txt
python3 _daykit_src/og.py      # social preview images daykit/assets/og-*.png (needs Node + Playwright)
```

Styles: `daykit/assets/site.css`. The widget and window pictures are HTML/CSS illustrations with sample data.

## Search engines

- Google Search Console: URL-prefix property `https://apgesto.github.io/widgets-public/`. Verify with the HTML file
  that Search Console gives (commit it to the repository root as is) or put the meta tag token into
  `GOOGLE_SITE_VERIFICATION` in `_daykit_src/build.py` and rebuild. Then submit `sitemap.xml`.
- Bing Webmaster Tools: import the site from Google Search Console, or use `BING_SITE_VERIFICATION`.
- IndexNow (Bing, Yandex and others): after a deploy that changes pages, run `python3 _daykit_src/indexnow.py`.
  The key file in the repository root (`<key>.txt`) must stay published.
