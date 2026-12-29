"""Write every HTML page of the site: the head, the header, the nav and the
footer live here once, and each page adds only its own content.

    python3 build-pages.py

Edit this file, never the .html files: they are overwritten.
"""
import os, re
D = os.path.dirname(os.path.abspath(__file__))

# The folder the site is served from. Only 404.html needs it: that page is shown
# at whatever address was wrong, at any depth, so its links cannot be relative.
# Change it to "/" when the site has its own domain.
SITE_ROOT = "/web-ui-foundation/"

LOGO = '''<svg viewBox="0 0 32 32" fill="none" aria-hidden="true" focusable="false">
          <path d="M16 3c3.6 3.9 5.4 7.6 5.4 11.2 0 3.6-1.8 7.3-5.4 11.1-3.6-3.8-5.4-7.5-5.4-11.1C10.6 10.6 12.4 6.9 16 3Z" fill="currentColor"/>
          <path d="M6 16.5c3.4-.7 6.1-.2 8.2 1.4 2 1.6 3.3 4.2 3.8 7.9-3.6.5-6.4-.1-8.4-1.8-2-1.6-3.2-4.2-3.6-7.5Z" fill="currentColor" opacity=".55"/>
          <path d="M26 16.5c-.4 3.3-1.6 5.9-3.6 7.5-2 1.7-4.8 2.3-8.4 1.8.5-3.7 1.8-6.3 3.8-7.9 2.1-1.6 4.8-2.1 8.2-1.4Z" fill="currentColor" opacity=".55"/>
        </svg>'''

NAV = [("index.html", "Home"), ("classes.html", "Classes"),
       ("about.html", "About"), ("contact.html", "Contact")]

def head(title, desc, canonical, og_desc=None, og_image="images/hero-1200.jpg"):
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <link rel="canonical" href="https://aarambhyoga.example/{canonical}">
  <link rel="icon" href="images/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="styles.css">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{og_desc or desc}">
  <meta property="og:image" content="https://aarambhyoga.example/{og_image}">
  <meta property="og:url" content="https://aarambhyoga.example/{canonical}">
</head>
<body>
  <a class="skip-link" href="#main">Skip to main content</a>

  <header class="site-header">
    <div class="container site-header__inner">
      <a class="logo" href="index.html">
        {LOGO}
        Aarambh Yoga
      </a>
      <nav aria-label="Main">
        <ul class="nav-list">
'''

def nav(current):
    out = []
    for href, label in NAV:
        cur = ' aria-current="page"' if href == current else ''
        out.append(f'          <li><a href="{href}"{cur}>{label}</a></li>')
    return "\n".join(out)

def after_nav():
    return '''
        </ul>
      </nav>
      <a class="button" href="contact.html">Book a free class</a>
    </div>
  </header>

  <main id="main" tabindex="-1">
'''

FOOT = '''  </main>

  <footer class="site-footer">
    <div class="container site-footer__inner">
      <p>© 2026 Aarambh Yoga, Kothrud, Pune</p>
      <p>A practice site for a course. The studio is invented, so please do not call or message its numbers.</p>
      <p><a href="contact.html">Contact</a> · <a href="tel:+912025431987">020 2543 1987</a></p>
    </div>
  </footer>
</body>
</html>
'''

def absolute(html):
    """Turn every relative href and src into one that starts at SITE_ROOT."""
    return re.sub(r'(href|src)="(?!https?:|tel:|mailto:|#|/)', rf'\1="{SITE_ROOT}', html)

def page(filename, title, desc, body, canonical=None, og_desc=None):
    canonical = filename if canonical is None else canonical
    html = head(title, desc, canonical, og_desc) + nav(filename) + after_nav() + body + FOOT
    if filename == "404.html":
        html = absolute(html)
    with open(os.path.join(D, filename), "w", encoding="utf-8") as f:
        f.write(html)
    return filename, len(html)

# ------------------------------------------------------------------ home
HOME_BODY = '''    <section class="hero">
      <div class="hero__media">
        <picture>
          <source
            type="image/webp"
            srcset="images/hero-400.webp 400w, images/hero-800.webp 800w, images/hero-1200.webp 1200w, images/hero-2000.webp 2000w"
            sizes="100vw">
          <img
            src="images/hero-1200.jpg"
            srcset="images/hero-400.jpg 400w, images/hero-800.jpg 800w, images/hero-1200.jpg 1200w, images/hero-2000.jpg 2000w"
            sizes="100vw"
            alt=""
            width="1200" height="675"
            fetchpriority="high">
        </picture>
      </div>
      <div class="hero__scrim"></div>
      <div class="hero__body">
        <div class="container">
          <p class="eyebrow eyebrow--on-image">Kothrud, Pune</p>
          <h1>Yoga that starts where you are</h1>
          <p>A small studio with small classes. Morning and evening hatha, vinyasa and pranayama, for complete beginners upwards.</p>
          <div class="hero__actions">
            <a class="button" href="contact.html">Book a free class</a>
            <a class="button button--ghost" href="classes.html">See the timetable</a>
          </div>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container stack">
        <h2>What we teach</h2>
        <p class="prose">Three kinds of class, each running several times a week. If you have never done yoga before, start with hatha — it is slower, and the teacher will talk you through every posture.</p>

        <ul class="grid-auto" role="list">
          <li>
            <article class="card">
              <div class="card__media">
                <picture>
                  <source type="image/webp" srcset="images/class-hatha-400.webp 400w, images/class-hatha-800.webp 800w" sizes="(min-width: 48rem) 22rem, 100vw">
                  <img src="images/class-hatha-800.jpg" srcset="images/class-hatha-400.jpg 400w, images/class-hatha-800.jpg 800w" sizes="(min-width: 48rem) 22rem, 100vw" alt="A class holding triangle pose on grey mats, in a studio with windows down one wall" width="800" height="533" loading="lazy">
                </picture>
              </div>
              <div class="card__body">
                <h3 class="card__title">Hatha</h3>
                <p>Slow, held postures with time to breathe and adjust. The place to begin.</p>
                <p class="card__meta">60 minutes · all levels</p>
              </div>
            </article>
          </li>
          <li>
            <article class="card">
              <div class="card__media">
                <picture>
                  <source type="image/webp" srcset="images/class-vinyasa-400.webp 400w, images/class-vinyasa-800.webp 800w" sizes="(min-width: 48rem) 22rem, 100vw">
                  <img src="images/class-vinyasa-800.jpg" srcset="images/class-vinyasa-400.jpg 400w, images/class-vinyasa-800.jpg 800w" sizes="(min-width: 48rem) 22rem, 100vw" alt="Three people lying forward on their mats, arms stretched out, partway through a sequence" width="800" height="533" loading="lazy">
                </picture>
              </div>
              <div class="card__body">
                <h3 class="card__title">Vinyasa</h3>
                <p>Postures linked into a continuous sequence, matched to the breath.</p>
                <p class="card__meta">60 minutes · some experience helps</p>
              </div>
            </article>
          </li>
          <li>
            <article class="card">
              <div class="card__media">
                <picture>
                  <source type="image/webp" srcset="images/class-pranayama-400.webp 400w, images/class-pranayama-800.webp 800w" sizes="(min-width: 48rem) 22rem, 100vw">
                  <img src="images/class-pranayama-800.jpg" srcset="images/class-pranayama-400.jpg 400w, images/class-pranayama-800.jpg 800w" sizes="(min-width: 48rem) 22rem, 100vw" alt="A woman sitting upright and still, breathing, with trees behind her" width="800" height="533" loading="lazy">
                </picture>
              </div>
              <div class="card__body">
                <h3 class="card__title">Pranayama</h3>
                <p>Seated breathing practice. No flexibility required, and no mat needed.</p>
                <p class="card__meta">40 minutes · all levels</p>
              </div>
            </article>
          </li>
        </ul>
      </div>
    </section>

    <section class="section section--surface">
      <div class="container stack">
        <h2>When we are open</h2>
        <dl class="hours prose">
          <div><dt>Monday to Friday</dt><dd>6:00 – 10:00, 17:00 – 20:00</dd></div>
          <div><dt>Saturday</dt><dd>7:00 – 11:00</dd></div>
          <div><dt>Sunday</dt><dd>Closed</dd></div>
        </dl>
        <p class="prose">Classes run at fixed times within those hours. The <a href="classes.html">timetable</a> has the detail.</p>
      </div>
    </section>

    <section class="section">
      <div class="container stack">
        <h2>Where to find us</h2>
        <p class="prose">
          Aarambh Yoga<br>
          Second floor, Shivneri Building<br>
          Karve Road, Kothrud, Pune 411038
        </p>
        <p><a href="tel:+912025431987">020 2543 1987</a> · <a href="https://wa.me/919876543210">WhatsApp us</a></p>
        <a class="map-link" href="https://www.openstreetmap.org/search?query=Karve%20Road%20Kothrud%20Pune">
          <img src="images/map-kothrud-800.jpg" alt="Aarambh Yoga on Karve Road, Kothrud, Pune — open in OpenStreetMap" width="800" height="500" loading="lazy">
        </a>
      </div>
    </section>
'''

# ------------------------------------------------------------------ classes
CLASSES_BODY = '''    <section class="section">
      <div class="container stack">
        <h1>Classes and timetable</h1>
        <p class="prose">Every class is capped at twelve people. Drop in for any of them, or book ahead if you would rather be sure of a mat.</p>

        <div class="table-wrap" tabindex="0" role="region" aria-labelledby="timetable-caption">
          <table class="timetable">
            <caption id="timetable-caption">Weekly class timetable, from 1 October 2026</caption>
            <thead>
              <tr>
                <th scope="col">Time</th>
                <th scope="col">Mon</th>
                <th scope="col">Tue</th>
                <th scope="col">Wed</th>
                <th scope="col">Thu</th>
                <th scope="col">Fri</th>
                <th scope="col">Sat</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <th scope="row">6:30</th>
                <td>Hatha</td><td>Vinyasa</td><td>Hatha</td><td>Vinyasa</td><td>Hatha</td><td>Hatha</td>
              </tr>
              <tr>
                <th scope="row">8:00</th>
                <td>Pranayama</td><td></td><td>Pranayama</td><td></td><td>Pranayama</td><td>Vinyasa</td>
              </tr>
              <tr>
                <th scope="row">9:00</th>
                <td>Hatha (gentle)</td><td>Hatha (gentle)</td><td>Hatha (gentle)</td><td>Hatha (gentle)</td><td>Hatha (gentle)</td><td></td>
              </tr>
              <tr>
                <th scope="row">17:30</th>
                <td>Vinyasa</td><td>Hatha</td><td>Vinyasa</td><td>Hatha</td><td>Vinyasa</td><td></td>
              </tr>
              <tr>
                <th scope="row">19:00</th>
                <td>Hatha</td><td>Pranayama</td><td>Hatha</td><td>Pranayama</td><td>Hatha</td><td></td>
              </tr>
            </tbody>
            <tfoot>
              <tr>
                <td colspan="7">Sunday closed. Public holidays are announced on WhatsApp.</td>
              </tr>
            </tfoot>
          </table>
        </div>

        <h2 id="what-to-bring">What to bring</h2>
        <ul class="prose">
          <li>Loose clothes you can bend in. That is genuinely all.</li>
          <li>Mats, blocks and straps are here, and free to use.</li>
          <li>Water. There is a filter on the landing if you forget.</li>
          <li>Come ten minutes early for your first class so we can say hello.</li>
        </ul>

        <h2 id="fees">Fees</h2>
        <dl class="hours prose">
          <div><dt>First class</dt><dd>Free</dd></div>
          <div><dt>Drop in</dt><dd>₹300</dd></div>
          <div><dt>Ten classes</dt><dd>₹2,400</dd></div>
          <div><dt>Monthly, unlimited</dt><dd>₹3,200</dd></div>
        </dl>
        <p class="prose">Cash, UPI or card at the desk. We do not take payment online.</p>
      </div>
    </section>
'''

# ------------------------------------------------------------------ about
ABOUT_BODY = '''    <section class="section">
      <div class="container stack">
        <h1>About the studio</h1>
        <p class="prose">Aarambh means beginning. We opened in 2019 above a bookshop on Karve Road, with eight mats and a leaking skylight. The skylight is fixed and the class size is still small on purpose — twelve people, so the teacher can actually see you.</p>

        <figure class="figure prose">
          <picture>
            <source type="image/webp" srcset="images/studio-400.webp 400w, images/studio-800.webp 800w, images/studio-1200.webp 1200w" sizes="(min-width: 48rem) 40rem, 100vw">
            <img src="images/studio-800.jpg" srcset="images/studio-400.jpg 400w, images/studio-800.jpg 800w, images/studio-1200.jpg 1200w" sizes="(min-width: 48rem) 40rem, 100vw" alt="A bright, empty practice room with a wooden reformer frame, two exercise balls and a long mirror" width="800" height="533" loading="lazy">
          </picture>
          <figcaption>The main room, before the 6:30 class.</figcaption>
        </figure>

        <h2>Who teaches</h2>
        <ul class="grid-auto" role="list">
          <li>
            <article class="card">
              <div class="card__media">
                <picture>
                  <source type="image/webp" srcset="images/teacher-meera-240.webp 240w, images/teacher-meera-480.webp 480w" sizes="(min-width: 48rem) 15rem, 100vw">
                  <img src="images/teacher-meera-480.jpg" srcset="images/teacher-meera-240.jpg 240w, images/teacher-meera-480.jpg 480w" sizes="(min-width: 48rem) 15rem, 100vw" alt="Meera Deshpande, seated cross-legged with her palms pressed together at her chest" width="480" height="480" loading="lazy">
                </picture>
              </div>
              <div class="card__body">
                <h3 class="card__title">Meera Deshpande</h3>
                <p>Teaches hatha and pranayama. Trained in Pune and Rishikesh; nineteen years of teaching, most of them here.</p>
                <p class="card__meta">Mornings, Monday to Saturday</p>
              </div>
            </article>
          </li>
          <li>
            <article class="card">
              <div class="card__media">
                <picture>
                  <source type="image/webp" srcset="images/teacher-anil-240.webp 240w, images/teacher-anil-480.webp 480w" sizes="(min-width: 48rem) 15rem, 100vw">
                  <img src="images/teacher-anil-480.jpg" srcset="images/teacher-anil-240.jpg 240w, images/teacher-anil-480.jpg 480w" sizes="(min-width: 48rem) 15rem, 100vw" alt="Anil Kulkarni, standing with his eyes closed and his palms together, greenery behind him" width="480" height="480" loading="lazy">
                </picture>
              </div>
              <div class="card__body">
                <h3 class="card__title">Anil Kulkarni</h3>
                <p>Teaches vinyasa. Came to yoga after a running injury and is sympathetic about stiff hamstrings.</p>
                <p class="card__meta">Evenings, Monday to Friday</p>
              </div>
            </article>
          </li>
        </ul>

        <h2>If you have never done this before</h2>
        <p class="prose">You do not need to be flexible, and you do not need to be able to touch your toes. Nobody will ask you to do a headstand. Come to a gentle hatha class at 9:00, stand at the back, and stop whenever you like — that is entirely normal and the teacher expects it.</p>
      </div>
    </section>
'''

# ------------------------------------------------------------------ contact
CONTACT_BODY = '''    <section class="section">
      <div class="container stack">
        <h1>Book a free class</h1>
        <p class="prose">Your first class is free, whichever one you choose. Message or call us, and we will confirm a time.</p>
        <p class="actions">
          <a class="button" href="https://wa.me/919876543210?text=Hello%2C%20I%20would%20like%20to%20book%20a%20free%20first%20class.%20My%20name%20is%20">Book on WhatsApp</a>
          <a class="button button--ghost" href="tel:+912025431987">Call 020 2543 1987</a>
        </p>

        <h2 id="form">The enquiry form</h2>
        <p class="notice"><strong>This form is a demonstration.</strong> It checks your answers, but it is not connected to anything and sends nothing. The WhatsApp and phone buttons show how a real studio would take bookings.</p>

        <!-- method="dialog" outside a dialog runs the browser's checks and then
             stops, so nothing typed here leaves the page. To connect the form,
             use method="post" and the address of whatever will receive it. -->
        <form class="form" method="dialog">
          <div class="field">
            <label for="name">Your name</label>
            <input type="text" id="name" name="name" autocomplete="name" required>
            <p class="field__error"><span aria-hidden="true">⚠</span> Please tell us your name.</p>
          </div>

          <div class="field">
            <label for="phone">Phone number</label>
            <p class="field__hint" id="phone-hint">Ten digits, starting 6 to 9. We reply on WhatsApp.</p>
            <input type="tel" id="phone" name="phone"
                   inputmode="numeric" autocomplete="tel"
                   pattern="[6-9][0-9]{9}" maxlength="10" required
                   aria-describedby="phone-hint"
                   title="A ten-digit Indian mobile number, starting 6 to 9">
            <p class="field__error"><span aria-hidden="true">⚠</span> Enter a ten-digit number starting 6 to 9.</p>
          </div>

          <div class="field">
            <label for="email">Email <span class="field__hint">(optional)</span></label>
            <input type="email" id="email" name="email" autocomplete="email">
            <p class="field__error"><span aria-hidden="true">⚠</span> That does not look like an email address.</p>
          </div>

          <div class="field">
            <label for="class">Which class</label>
            <select id="class" name="class" required>
              <option value="">Choose a class</option>
              <option value="hatha">Hatha — slow, for beginners</option>
              <option value="hatha-gentle">Hatha (gentle) — 9:00 weekdays</option>
              <option value="vinyasa">Vinyasa — continuous, some experience</option>
              <option value="pranayama">Pranayama — seated breathing</option>
              <option value="unsure">I am not sure yet</option>
            </select>
            <p class="field__error"><span aria-hidden="true">⚠</span> Please choose a class.</p>
          </div>

          <fieldset class="field">
            <legend>When suits you</legend>
            <label class="checkbox"><input type="radio" name="when" value="morning" checked> Mornings, 6:30 to 10:00</label>
            <label class="checkbox"><input type="radio" name="when" value="evening"> Evenings, 17:30 to 20:00</label>
            <label class="checkbox"><input type="radio" name="when" value="either"> Either is fine</label>
          </fieldset>

          <div class="field">
            <label for="notes">Anything we should know <span class="field__hint">(optional)</span></label>
            <textarea id="notes" name="notes" rows="4" maxlength="500"
                      placeholder="An injury, a recent operation, or simply that you have never done yoga before."></textarea>
          </div>

          <label class="checkbox">
            <input type="checkbox" name="whatsapp" value="yes" checked>
            <span>It is fine to reply on WhatsApp</span>
          </label>

          <p class="form__checked">Every answer passes. A connected form would now send them; this one stops here.</p>
          <div>
            <button class="button" type="submit">Check my answers</button>
          </div>
        </form>

        <h2 id="other-ways">Other ways to reach us</h2>
        <p class="prose">
          <a href="tel:+912025431987">020 2543 1987</a> ·
          <a href="https://wa.me/919876543210">WhatsApp</a> ·
          <a href="mailto:hello@aarambhyoga.example">hello@aarambhyoga.example</a>
        </p>
        <p class="prose">
          Second floor, Shivneri Building<br>
          Karve Road, Kothrud, Pune 411038
        </p>
        <a class="map-link" href="https://www.openstreetmap.org/search?query=Karve%20Road%20Kothrud%20Pune">
          <img src="images/map-kothrud-800.jpg" alt="Aarambh Yoga on Karve Road, Kothrud, Pune — open in OpenStreetMap" width="800" height="500" loading="lazy">
        </a>
      </div>
    </section>
'''

# ------------------------------------------------------------------ 404
NOTFOUND_BODY = '''    <section class="section">
      <div class="container stack prose">
        <h1>That page is not here</h1>
        <p>The link may be old, or we may have moved something. These are all the pages there are:</p>
        <ul>
          <li><a href="index.html">Home</a></li>
          <li><a href="classes.html">Classes and timetable</a></li>
          <li><a href="about.html">About the studio</a></li>
          <li><a href="contact.html">Book a free class</a></li>
        </ul>
        <p>Or call us on <a href="tel:+912025431987">020 2543 1987</a>.</p>
      </div>
    </section>
'''

made = [
  page("index.html", "Aarambh Yoga — Hatha and vinyasa classes in Kothrud, Pune",
       "A small yoga studio in Kothrud, Pune. Morning and evening hatha, vinyasa and pranayama classes for complete beginners upwards. First class free.",
       HOME_BODY, canonical="",
       og_desc="Morning and evening classes for complete beginners upwards. First class free."),
  page("classes.html", "Classes and timetable — Aarambh Yoga",
       "The weekly timetable for hatha, vinyasa and pranayama classes at Aarambh Yoga, Kothrud, Pune. Fees, and what to bring to your first class.",
       CLASSES_BODY),
  page("about.html", "About the studio — Aarambh Yoga",
       "A small yoga studio on Karve Road, Kothrud, open since 2019. Meet the two teachers, and what to expect if you have never done yoga before.",
       ABOUT_BODY),
  page("contact.html", "Book a free class — Aarambh Yoga",
       "Book your first class at Aarambh Yoga in Kothrud, Pune. Your first class is free. Phone, WhatsApp and the studio address.",
       CONTACT_BODY),
  page("404.html", "Page not found — Aarambh Yoga",
       "That page could not be found. Here is everything on the Aarambh Yoga site.",
       NOTFOUND_BODY),
]
for n, size in made:
    print(f"{n:16s} {size:6d} bytes")
