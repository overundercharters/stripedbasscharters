"""Build a feeder site's sub-pages (trip pages, privacy page, sitemap).

Run:  python3 tools/build_pages.py
All site-specific settings and content live in site_config.py at the repo
root. This file is the shared engine: header, footer, page layouts. The home
page (index.html) is hand-written per site.
"""
import json
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urlencode

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import site_config as C  # noqa: E402

SITE, RATES, ADDRESS, TEL, TRIPS = C.SITE, C.RATES, C.ADDRESS, C.TEL, C.TRIPS
SMS = f"sms:{C.SMS_NUMBER}?&amp;body={C.SMS_BODY}"


def book(kind, campaign):
    """Short booking link, tagged so GHL shows which site and button the booking came from."""
    q = urlencode({"utm_source": C.DOMAIN, "utm_medium": "website", "utm_campaign": campaign})
    return f"{C.BOOK_BASE}{kind}?{q}".replace("&", "&amp;")


ICON_SMS = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M4 4h16a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H8l-4 4V6a2 2 0 0 1 2-2z"/></svg>'
ICON_TEL = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1L6.6 10.8z"/></svg>'
ICON_ASK = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20zm1 15h-2v-2h2v2zm1.6-6.4-.9.9c-.7.7-1.2 1.3-1.2 2.5h-2v-.5c0-1.1.5-2.1 1.2-2.8l1.2-1.3c.4-.4.6-.9.6-1.4a2 2 0 0 0-4 0H7.5a4.5 4.5 0 0 1 9 0c0 .9-.4 1.8-1 2.6z"/></svg>'

CONSENT = ('By texting us or sending the form, you agree to receive text messages from Over Under Charters '
           'about your inquiry and trip. Message frequency varies. Msg &amp; data rates may apply. '
           'Reply STOP to opt out, HELP for help. See our <a href="/privacy/">Privacy Policy &amp; SMS Terms</a>.')


def head(title, desc, path, image="/img/share.jpg", noindex=False):
    robots = '<meta name="robots" content="noindex">\n' if noindex else ""
    nav = "".join(f'<a href="{h}">{t}</a>' for h, t in C.NAV)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{robots}<link rel="canonical" href="{SITE}{path}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Ctext y='.9em' font-size='90'%3E%F0%9F%8E%A3%3C/text%3E%3C/svg%3E">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:site_name" content="{C.SITE_NAME}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{SITE}{image}">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Anton&family=Archivo:wght@400;600;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css">
</head>
<body>

<header id="hdr"><div class="wrap">
  <a class="logo" href="/">{C.LOGO_HTML}</a>
  <nav>{nav}</nav>
  <div class="hcta">
    <a class="btn ghost js-ask" href="/#book">Ask a question</a>
    <a class="btn ghost" href="{SMS}">Text us</a>
    <a class="btn" href="{TEL}">Call {C.TEL_SHOW}</a>
  </div>
</div></header>
"""


def foot(schemas=(), page="page", kind=None):
    blocks = "".join(f'<script type="application/ld+json">\n{json.dumps(s, indent=1)}\n</script>\n' for s in schemas)
    triplinks = " &middot; ".join(f'<a href="/trips/{t["slug"]}/">{t["short"]}</a>' for t in TRIPS)
    social = " &middot; ".join(f'<a href="{u}" rel="noopener" target="_blank">{n}</a>' for u, n in C.SOCIAL)
    return f"""
<nav class="mbar" aria-label="Quick contact">
  <a href="{TEL}">{ICON_TEL}Call</a>
  <a href="{SMS}">{ICON_SMS}Text</a>
  <a class="js-ask" href="/#book">{ICON_ASK}Ask</a>
  <a class="hot" href="{book(kind or C.DEFAULT_BOOK, page + '-mobilebar')}" target="_blank" rel="noopener">Book</a>
</nav>

<footer><div class="wrap">
  <span>&copy; <span id="yr">{date.today().year}</span> Over Under Charters &middot; {C.SITE_NAME} &middot; {ADDRESS}</span>
  <span class="footlinks">{triplinks} &middot; <a href="/privacy/">Privacy</a></span>
  <span>{social}</span>
</div></footer>
{blocks}<script src="/assets/site.js" data-chat="{C.GHL_CHAT_WIDGET}"></script>
</body>
</html>
"""


def trip_page(t):
    path = f"/trips/{t['slug']}/"
    others = [o for o in TRIPS if o is not t]
    facts = "".join(f"<div><span>{k}</span><b>{v}</b></div>" for k, v in t["facts"])
    intro = "".join(f"<p>{p}</p>" for p in t["intro"])
    tl = "".join(f"<li><b>{a}</b>{b}</li>" for a, b in t["timeline"])
    chips = "".join(f"<li>{s}</li>" for s in t["species"])
    fit = "".join(f"<li>{f}</li>" for f in t["fit"])
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in t["faq"])
    other_cards = "".join(
        f'<a class="trip rv" href="/trips/{o["slug"]}/"><img src="/img/{o["img"]}.webp" alt="{o["alt"]}" loading="lazy">'
        f'<span class="hrs">{o["hrs"]}<small>HRS</small></span><h3>{o["name"]}</h3><p>{o["lede"].split(". ")[0]}.</p>'
        f'<span class="go">See this trip &rarr;</span></a>' for o in others)
    # "More trips" section only when the site has other trips to show.
    others_block = (f'  <h2 class="rv" style="margin-top:64px">{C.OTHERS_HEADING}</h2>\n'
                    f'  <div class="others">{other_cards}</div>') if others else ""
    schemas = [
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": C.SITE_NAME, "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": t["name"], "item": SITE + path}]},
        {"@context": "https://schema.org", "@type": "TouristTrip", "name": t["name"] + " " + C.LOCATION_SUFFIX,
         "description": t["desc"], "url": SITE + path, "image": f"{SITE}/img/{t['img']}.webp",
         "touristType": "Sport fishing",
         "provider": {"@id": SITE + "/#business"},
         "offers": {"@type": "Offer", "url": RATES, "availability": "https://schema.org/InStock"}},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]},
    ]
    bk = t.get("book", C.DEFAULT_BOOK)
    dep = C.DEPOSIT.get(bk, "$500")
    if bk:
        hero_btns = (f'<a class="btn" href="{book(bk, t["slug"] + "-hero")}" target="_blank" rel="noopener">Check dates &amp; book</a>\n'
                     f'      <a class="btn ghost" href="{SMS}">{ICON_SMS}Text us now</a>')
        bottom_btns = (f'<a class="btn" href="{book(bk, t["slug"] + "-bottom")}" target="_blank" rel="noopener">Check dates &amp; book</a>\n'
                       f'      <a class="btn ghost" href="{SMS}">{ICON_SMS}Text {C.SMS_SHOW}</a>')
        deposit_faq = (f'<details><summary>How does the deposit work?</summary><p>A {dep} non-refundable deposit reserves your date when you book online. '
                       "If we have to cancel because of weather, we'll offer you another date or refund your deposit.</p></details>")
        book_lede = "Pick a date and pay the deposit online, or text us your dates and group size and we'll get right back to you."
    else:  # no online calendar for this trip yet: text or call to book
        hero_btns = (f'<a class="btn" href="{SMS}">{ICON_SMS}Text us to book</a>\n'
                     f'      <a class="btn ghost" href="{TEL}">{ICON_TEL}Call {C.TEL_SHOW}</a>')
        bottom_btns = (f'<a class="btn" href="{SMS}">{ICON_SMS}Text {C.SMS_SHOW}</a>\n'
                       f'      <a class="btn ghost" href="{TEL}">{ICON_TEL}Call {C.TEL_SHOW}</a>')
        deposit_faq = ("<details><summary>How does the deposit work?</summary><p>A non-refundable deposit reserves your date. "
                       "If we have to cancel because of weather, we'll offer you another date or refund your deposit.</p></details>")
        book_lede = "Text or call us with your dates and group size, and we'll confirm a boat and a time."
    body = f"""
<section class="subhero">
  <img class="bg" src="/img/{t['img']}.webp" alt="{t['alt']}" fetchpriority="high">
  <div class="wrap">
    <div class="crumbs"><a href="/">{C.SITE_NAME}</a> &rsaquo; {t['name']}</div>
    <h1>{t['h1']}</h1>
    <p>{t['lede']}</p>
    <div class="cta">
      {hero_btns}
    </div>
  </div>
</section>

<section class="band"><div class="wrap">
  <div class="facts rv">{facts}</div>
  <div class="prose">
    <h2 class="rv">The trip</h2>
    {intro}
    <h2 class="rv">How the day goes</h2>
    <ol class="timeline">{tl}</ol>
    <h2 class="rv">What you'll catch</h2>
    <ul class="chips">{chips}</ul>
    <p>{t['season']}</p>
    <h2 class="rv">Is this the trip for you?</h2>
    <ul>{fit}</ul>
    <p>{C.BOATS_LINE} Trips depart {ADDRESS}.</p>
    <h2 class="rv">Good to know</h2>
    <div class="faq">{faq}
      <details><summary>How much does it cost?</summary><p>Current rates for every trip are always on our <a href="{RATES}">rates page</a>.</p></details>
      {deposit_faq}
    </div>
    <p style="margin-top:22px">More questions? See the <a href="/#faq">full FAQ</a> or ask our AI, 24/7.</p>
  </div>

  <div class="ctaband rv">
    <span class="eyebrow">{t.get("eyebrow", "Dates fill fast in summer")}</span>
    <h2>Book your {t['name'].lower()}</h2>
    <p class="lede">{book_lede}</p>
    <div class="bookbtns">
      {bottom_btns}
      <a class="btn ask js-ask" href="/#book">Ask our AI</a>
    </div>
    <p style="margin:6px 0 0"><a class="ratelink" href="{RATES}">See current rates</a> &middot; Call <a class="ratelink" href="{TEL}">{C.TEL_SHOW}</a></p>
    <p class="consent">{CONSENT}</p>
  </div>

{others_block}
</div></section>
"""
    return head(t["title"], t["desc"], path, image=f"/img/{t['img']}.webp") + body + foot(schemas, t["slug"], bk)


def privacy_page():
    path = "/privacy/"
    body = f"""
<section class="band" style="padding-top:140px"><div class="wrap prose">
  <div class="crumbs"><a href="/">{C.SITE_NAME}</a> &rsaquo; Privacy Policy &amp; SMS Terms</div>
  <h1 style="font-size:clamp(40px,6vw,76px)">Privacy Policy &amp; SMS Terms</h1>
  <p>Last updated: {C.PRIVACY_UPDATED}</p>
  <p>{C.SITE_NAME} ({C.DOMAIN}) is operated by Over Under Holdings LLC, doing business as Over Under Charters ("we", "us"). This page explains what information we collect, how we use it, and the terms for our text messages.</p>

  <h2>Information we collect</h2>
  <ul>
    <li><b>Information you give us:</b> your name, phone number, email address, trip dates, group size and anything else you send through our forms, booking calendar, chat, text messages, email or phone calls.</li>
    <li><b>Booking and payment:</b> when you book online, deposits are processed by our payment processor (Square). We do not see or store your full card number.</li>
    <li><b>Website usage:</b> like most websites, our site and the services it uses (such as our chat and booking tools and Google Fonts) may collect basic technical information like your IP address, browser type and pages visited, and may use cookies to make chat and booking work.</li>
  </ul>

  <h2>How we use it</h2>
  <ul>
    <li>To answer your questions, book and confirm your trip, and contact you about it (including weather updates and schedule changes).</li>
    <li>To process deposits and payments.</li>
    <li>To send occasional updates about trips and availability if you have agreed to receive them. You can opt out at any time.</li>
    <li>To run and improve our website and customer service.</li>
  </ul>

  <h2>How we share it</h2>
  <p>We do not sell your personal information. We share it only with the service providers that help us run our business, such as our customer messaging and booking platform, our payment processor and our email provider, and only so they can provide those services to us. We may also disclose information if required by law.</p>
  <p><b>No mobile information will be shared with third parties or affiliates for marketing or promotional purposes.</b> Text messaging opt-in data and consent are not shared with any third parties.</p>

  <h2>SMS / text message terms</h2>
  <ul>
    <li><b>Program:</b> Over Under Charters sends text messages about your inquiry, bookings, trip details, reminders, weather updates and, if you opt in, occasional offers.</li>
    <li><b>How you opt in:</b> by texting us, by checking the consent box or submitting a form on our site, or by giving us your number and agreeing to receive texts.</li>
    <li><b>Message frequency</b> varies based on your inquiry and bookings.</li>
    <li><b>Message and data rates may apply.</b></li>
    <li><b>To opt out,</b> reply STOP to any message. You'll get one confirmation and no further texts unless you opt in again.</li>
    <li><b>For help,</b> reply HELP or contact us at {C.TEL_SHOW} or info@overundercharters.com.</li>
    <li>Carriers are not liable for delayed or undelivered messages.</li>
  </ul>

  <h2>Keeping your information safe</h2>
  <p>We use reputable service providers and reasonable safeguards to protect your information, and we keep it only as long as we need it for the purposes above or as required by law.</p>

  <h2>Your choices</h2>
  <p>You can ask us to see, correct or delete the personal information we hold about you, or to stop sending you messages, by contacting us below.</p>

  <h2>Children</h2>
  <p>Our website is not directed to children under 13, and we do not knowingly collect their personal information.</p>

  <h2>Changes</h2>
  <p>We may update this page from time to time. The date at the top shows when it was last changed.</p>

  <h2>Contact us</h2>
  <p>Over Under Charters (Over Under Holdings LLC)<br>
  Trips depart {ADDRESS}<br>
  Phone: <a href="{TEL}">{C.TEL_SHOW}</a> &middot; Text: {C.SMS_SHOW}<br>
  Email: <a href="mailto:info@overundercharters.com">info@overundercharters.com</a></p>
</div></section>
"""
    return head(f"Privacy Policy & SMS Terms | {C.SITE_NAME}",
                f"How {C.SITE_NAME} (Over Under Charters) collects and uses your information, and the terms for our text messages.",
                path) + body + foot(page="privacy")


def main():
    for t in TRIPS:
        out = ROOT / "trips" / t["slug"] / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(trip_page(t))
    out = ROOT / "privacy" / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(privacy_page())
    urls = ["/"] + [f"/trips/{t['slug']}/" for t in TRIPS] + ["/privacy/"]
    today = date.today().isoformat()
    sm = "".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{today}</lastmod></url>\n" for u in urls)
    (ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n'
                                      '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + sm + "</urlset>\n")
    print("built", len(TRIPS), "trip pages + privacy + sitemap")


if __name__ == "__main__":
    main()
