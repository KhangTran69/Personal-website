# Personal Website

## Repository status

Khang Tran selected this repository as the canonical source for future portfolio website changes on 2026-11-20. The currently deployed site is still served from [KhangTran-812/Personal-website](https://github.com/KhangTran-812/Personal-website) at [khangtran-812.github.io/Personal-website](https://khangtran-812.github.io/Personal-website/). Changes in this repository alone do not update that live site; aligning its Pages deployment with this source is a separate reviewed deployment change.

Portfolio of **Khang B. Tran** — CS student & aspiring application developer (Angeles City, PH).

Built with plain HTML/CSS/JS — no build step. Dark slate theme, emerald accent,
Poppins / Inter / Roboto Mono via Google Fonts, Typed.js typing effect.

## Structure

```
index.html    # all sections: hero, about, projects, skills, experience, contact
style.css     # theme tokens in :root, responsive at 960px / 760px
script.js     # typing effect, mobile nav, scrollspy, reveal-on-scroll, footer year
resume.pdf    # downloadable resume (generated from the fixed DOCX)
images/       # portrait, favicon.svg, projects/*.svg preview cards
```

## Behavior review map

| Behavior | Read first | Verification evidence and limits |
|----------|------------|----------------------------------|
| Mobile navigation opens, updates `aria-expanded`, and closes after a link is chosen | [`index.html` nav controls](index.html#L24-L34), [`initNav`](script.js#L38-L56), [responsive nav styles](style.css#L650-L668) | [The Chromium check](scripts/check_browser.py) opens the menu by keyboard, follows the Projects link, and verifies the PDF download. Assistive-technology output needs a manual check. |
| Active section highlighting and reveal-on-scroll | [`initScrollspy` and `initReveal`](script.js#L58-L110), [active-link and reveal styles](style.css#L97-L106) and [motion styles](style.css#L634-L695) | `node --check script.js` checks syntax only. Static checks do not verify observer behavior, animation, or reduced-motion rendering. |
| Local section links and bundled assets | [`index.html`](index.html), [`check_site.py`](scripts/check_site.py), [`test_check_site.py`](tests/test_check_site.py) | CI runs `python scripts/check_site.py` and `python -m unittest discover -s tests -v`. These cover local paths and in-page anchors, not external destinations or visual layout. |
| Typing fallback and current footer year | [`#typed`](index.html#L44), [`#year`](index.html#L254), [`initTyped`](script.js#L15-L36), and [`initYear`](script.js#L112-L116) | `node --check script.js` checks syntax only; dynamic rendering is not covered by automated tests. |

For changes to interactive behavior, inspect the linked HTML, JavaScript, and CSS together, then check desktop and mobile behavior in a browser. The repository's automated checks do not establish visual or screen-reader behavior.

## Run locally

Run `python3 scripts/check_site.py` to verify local assets and section links,
and `node --check script.js` to check JavaScript syntax. CI also checks the
mobile menu, featured project link destinations, and résumé download in Chromium.
The browser test uses a local server and checks external link URLs without visiting them.

```bash
python3 -m pip install playwright==1.60.0
python3 -m playwright install chromium
python3 scripts/check_browser.py
```

```bash
python3 -m http.server 8123
# open http://127.0.0.1:8123
```

(Open `index.html` directly also works — no server required.)

## Deploy (GitHub Pages)

The live portfolio URL, https://khangtran-812.github.io/Personal-website/, is
currently served from [KhangTran-812/Personal-website](https://github.com/KhangTran-812/Personal-website).
This repository is the canonical source, but is not yet the live Pages source;
commits here do not publish updates to the current live URL. Aligning the Pages
deployment with this canonical repository requires a separate reviewed
release change.

The manual Pages workflow can publish the canonical `main` branch at
https://khangtran69.github.io/Personal-website/ once this repository uses
GitHub Actions as its Pages source. It packages the site files, checks the
package, and publishes only when explicitly run from `main`. Check the new URL
on mobile and confirm the résumé and project links before changing any public
portfolio links. The previous URL is managed by the other repository.

## Editing notes

- Theme colors and fonts are CSS custom properties at the top of `style.css`.
- Project cards live in `index.html` under `#projects`. The Garbage Route
  Optimizer and QA graphics are authored illustrations, labeled as previews;
  the PoPify, help-desk, and SMS images are app captures. Keep that distinction
  clear when replacing assets.
- `resume.pdf`: edit the DOCX source, then regenerate:
  `soffice --headless --convert-to pdf --outdir . <file>.docx` and rename to `resume.pdf`.
- Factual metrics (426 tests, 100% pass rate, 41,575 views…) come from the
  resume — keep them in sync when the resume changes.
