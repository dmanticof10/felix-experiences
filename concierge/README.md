# Felix Concierge

One-page website for Felix Concierge in Buenos Aires, in English, Spanish, French, Hebrew and Russian.

- Text: `content/<lang>.json` (same keys in every language).
- Build: `python3 build.py site`. The finished site goes into `site/`, which is committed; Netlify publishes that folder as-is.
- Requests arrive in Netlify under Forms → `concierge`.
- Styles and scripts (`site.css`, `site.js`) are shared with the Felix Experiences site; `concierge.css` holds the additions.
