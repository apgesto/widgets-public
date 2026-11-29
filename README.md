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
