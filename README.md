# Aarambh Yoga — Web UI Foundation capstone

The finished site from the capstone of
[Web UI Development Foundation](https://riztechacademy.com/learn/web-ui-foundation)
at RizTech Academy.

A four-page site for a small yoga studio in Kothrud, Pune. **HTML and CSS only** —
no framework, no build step, and no JavaScript anywhere.

**Live: <https://riztech-academy.github.io/web-ui-foundation/>**

**This is here to compare against when you are stuck, not to start from.** Build
your own and look at this when something will not work.

## Running it

There is nothing to install.

```bash
git clone https://github.com/RizTech-Academy/web-ui-foundation.git
cd web-ui-foundation
python3 -m http.server 5601
```

Then open <http://localhost:5601>.

To open it on your phone, bind to your network instead and use your machine's
address — `ipconfig getifaddr en0` on a Mac:

```bash
python3 -m http.server 5601 --bind 0.0.0.0
```

## What is here

```
index.html        home: hero, the three class types, hours, location
classes.html      the weekly timetable, what to bring, fees
about.html        the studio and the two teachers
contact.html      how to book, and a demonstration form
404.html          a not-found page with the full navigation on it
styles.css        one file, in cascade layers
images/           JPEG and WebP at several widths, plus SVG
build-pages.py    writes all five pages from one header, nav and footer
fetch-photos.py   re-downloads the photographs and cuts them to size
make-images.py    regenerates the one remaining generated image, the map
make-webp.sh      makes a WebP beside every JPEG
```

`build-pages.py` exists because a static site has no includes, and five copies of
a header drift apart. Edit the Python, not the HTML files, then run
`python3 build-pages.py`.

`404.html` is the only page whose links start at the root. GitHub Pages shows it at
whatever address was wrong, at any depth, so a relative link would break there.
The prefix is `SITE_ROOT` in `build-pages.py`. Set it to `/` if you serve the site
from its own domain, or while you test the 404 page on localhost.

## The booking form does not send

There is no server behind this site, so nothing can receive a form. The page says
so, and books through a WhatsApp link and a phone link instead. The form stays as
a validation example: `method="dialog"` outside a dialog runs the browser's checks
and then stops. To connect it, use `method="post"` and put the address of a form
service, or of your own application, in `action`. Then remove the notice.

The studio is invented. GitHub Pages is fine for a demonstration like this one, but
its terms do not allow running an online business on it, so host a real studio's
site somewhere that does.

## What it demonstrates, by module

| Module | In this site |
|---|---|
| 1 HTML | landmarks, a real `<table>` with `scope` and `<caption>`, a labelled form, `tel:` and `wa.me` links |
| 2 CSS | cascade layers, two-layer colour tokens, `#767676` borders, `system-ui` |
| 3 Layout | `auto-fit` card grids, a hero built from overlapping grid items, `margin-inline-end: auto` |
| 4 Responsive | `clamp()` type with a `rem` term, `srcset`/`sizes`, dark mode, reduced motion, container queries on the cards |
| 5 Accessibility | skip link, `:focus-visible`, `aria-current`, `alt` that replaces the image |
| 6 Modern CSS | `:has()` for form errors, `accent-color` |
| 7 Best practices | one class per rule, no ids, no `!important` outside the motion safety net |

## Measured

The home page with an empty cache, served locally with gzip from a
`/web-ui-foundation/` folder, at 1280px wide on an ordinary screen:

```
Requests           6         (7 after scrolling to the map)
Transferred        133 KB    (141 KB after that scroll)
Largest transfer   hero-2000.webp, 80.0 KB
Stylesheet         17.2 KB, 5.3 KB gzipped on the wire
Heaviest file      hero-2000.jpg, 171 KB — the WebP is what actually ships
Contrast           every text element passes AA in both light and dark mode
Keyboard           15 stops, all with a visible ring, order matches the page
320px              no horizontal scroll; the timetable scrolls inside its wrapper
```

On a high-density laptop screen it is 181 KB, and on a 375px high-density phone
124 KB. The deployed site differs by a little, because the host adds its own headers
and the browser also asks for the favicon.

The figures sit well inside the 500 KB and 20-request budget the course teaches,
with the photographs costing roughly five times what the old generated
placeholders did. That is the honest price of real imagery, and it is still a
light page.

The hero text was measured against the **composited image and gradient**, pixel by
pixel, not against an assumed background. The worst pixel under any hero text is
5.33:1, under the headline at 375px, where `object-fit: cover` brings the bright
window behind the text; the scrim's weak end stays at `0.55` because of it.

## About the images

The photographs are real, from [Pexels](https://www.pexels.com/). `fetch-photos.py`
downloads them and crops each one to the width and aspect ratio the HTML already
asks for, so the filenames never change.

| File | Photo |
|---|---|
| `hero-*` | <https://www.pexels.com/photo/29490926/> |
| `studio-*` | <https://www.pexels.com/photo/25599832/> |
| `class-hatha-*` | <https://www.pexels.com/photo/8436610/> |
| `class-vinyasa-*` | <https://www.pexels.com/photo/8436577/> |
| `class-pranayama-*` | <https://www.pexels.com/photo/3059892/> |
| `teacher-meera-*` | <https://www.pexels.com/photo/3822454/> |
| `teacher-anil-*` | <https://www.pexels.com/photo/6787354/> |

The Pexels licence allows commercial use and requires no attribution. Crediting
the source anyway costs nothing and is the decent thing to do.

`map-kothrud-800.jpg` is the exception: it is still a generated plan view from
`make-images.py`. Map tiles carry their own licence and attribution rules, so a
drawn stand-in keeps the repository free of someone else's terms.

Because the photographs are real, every `alt` describes what is actually in the
frame. The hero keeps `alt=""` — the `<h1>` beside it carries the meaning, so the
photograph is decorative. The map sits inside a link, so its `alt` names the
destination rather than the picture.

WebP saves **45%** across these photographs (790 KB of JPEG becomes 436 KB), and
**50%** on the hero alone. The generated map saves 75% — smooth, flat images
compress far better than photographs do, which is why a placeholder-based
measurement flatters the format. 45% is the number to expect from real work.

There is no AVIF here because this machine had no AVIF encoder. Add `avifenc`
and a third `<source>` if you have one.

## Licence

The code is free to use for any purpose. The business, its address, the phone
number and the teachers are invented.
