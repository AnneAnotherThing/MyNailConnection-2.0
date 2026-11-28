# Build the MNC answer pages (first four locked 2026-11-24 8:21 PM; booking and
# fill-a-cancellation locked 2026-11-27 by Anne, "Lock it").
#
# Each page answers one question people ask Google and the chat assistants,
# short answer first, then detail, then an FAQ with FAQPage schema.
# Every claim comes from llms.txt / the live site; no prices on these pages.
#
# Run: python build_answer_pages.py   (writes the four .html files at repo root)
# After any edit: run this, then deploy/sync.sh (sync.sh copies all four,
# and they are in sitemap.xml and llms.txt).
import json, pathlib, html

SITE = "https://mynailconnection.com"
APP_STORE = "https://apps.apple.com/app/id6764125663"
PLAY = "https://play.google.com/store/apps/details?id=com.mynailconnection.app"

PAGES = [
  {
    "slug": "find-a-nail-tech-phoenix",
    "title": "How to find a good nail tech near you in Phoenix",
    "meta": "See a nail tech's real work before you book. My Nail Connection is a free app with a Gallery of real sets from nail techs around Phoenix, filtered by style and distance.",
    "eyebrow": "For clients",
    "h1": "How do I find a good nail tech near me in Phoenix?",
    "short": "Look at her real work before you book. My Nail Connection is a free app with a Gallery of real sets from nail techs around the Valley. Filter by shape, type, style and distance, save the looks you love, then book, call or text the tech right from her profile. Clients never pay a booking fee.",
    "sections": [
      ("What to look for in a nail tech",
       ["<b>Photos of her own work.</b> Not stock photos or reposts. The sets she actually did tell you more than any review.",
        "<b>The look you want.</b> If you want almond chrome, French, 3D or gel-X, find a tech whose gallery is full of it.",
        "<b>How far she is.</b> You will be going back every few weeks, so close by matters.",
        "<b>An easy way to reach her.</b> Book, call or text, whichever she offers, without hunting through DMs."]),
      ("How My Nail Connection helps",
       ["The <b>Gallery</b> shows real nail work from techs near you. Filter by shape, type, style and distance.",
        "Tap a set you love to open that tech's profile, see more of her work, and book, call or text her.",
        "Save looks to show your tech, and favorite your go-to tech so she is one tap away.",
        "Need nails soon? The <b>What's happening</b> board shows techs who posted <b>Available now</b>."]),
      ("Where around Phoenix",
       ["Nail techs on My Nail Connection work all over the Valley, from Glendale, Peoria and Surprise to Scottsdale, Tempe, Mesa and Gilbert, and in Phoenix itself.",
        "Set your distance in the Gallery and you only see techs close enough to matter."]),
    ],
    "faq": [
      ("Is My Nail Connection free for clients?", "Yes. It is free for clients, always, with no booking fees."),
      ("Can I find a nail tech for a specific look?", "Yes. The Gallery filters by shape, type and style, such as almond, chrome, French, 3D or gel-X, and by distance, so you see real work in the look you want."),
      ("Can I book a nail appointment today?", "Often, yes. Techs post Available now on the What's happening board when they have an opening, and you can post what you need so techs reply Interested."),
      ("Is My Nail Connection only in Phoenix?", "No. Nail techs join from all over the US, and the Phoenix area has the most of them so far."),
      ("Does My Nail Connection do hair, lashes or brows?", "No. It is built for nails only."),
    ],
  },
  {
    "slug": "nails-today",
    "title": "Where to get your nails done today, near you",
    "meta": "Need nails today or this week? On My Nail Connection, nail techs post Available now and clients post what they need. Techs nearby reply and you book, call or text.",
    "eyebrow": "For clients",
    "h1": "Where can I get my nails done today?",
    "short": "Check the What's happening board in the My Nail Connection app. Nail techs post Available now when they have an opening, and you can post what you need, where and by when. Techs nearby reply Interested, and you get her profile with a Call, Text or Book button. It is free for clients.",
    "sections": [
      ("Two ways to find a same-day opening",
       ["<b>See who is open.</b> A tech posts Available now with an end time and a note, and her work glows in the Gallery for clients looking right now.",
        "<b>Ask for what you need.</b> Post your city, a photo if you have one, the date you need it by and how far you would travel. Techs reply Interested."]),
      ("What happens when a tech replies",
       ["You get that tech's profile and her Call, Text or Book button, so you can see her work and set it up.",
        "Each tech chooses how far she travels, 10, 25 or 50 miles or her whole state, and gets a notification when a request lands within reach."]),
      ("Safe to use",
       ["Every post can be reported and any person blocked. Reports are handled within 24 hours."]),
    ],
    "faq": [
      ("How do I find a nail tech with an opening today?", "Open the What's happening board in My Nail Connection to see techs who posted Available now, or post your own request so nearby techs reply Interested."),
      ("Does it cost anything to post a request?", "No. My Nail Connection is free for clients, with no booking fees."),
      ("Can I add a photo of the nails I want?", "Yes. A request can include a photo, your city, the date you need it by and how far you would travel."),
      ("What if someone posts something inappropriate?", "Every post can be reported or the person blocked, and reports are handled within 24 hours."),
    ],
  },
  {
    "slug": "get-nail-clients",
    "title": "How nail techs get new clients, free",
    "meta": "Be found by clients searching your look and your area. My Nail Connection gives nail techs a free profile and gallery, with no commission and no per-booking fee.",
    "eyebrow": "For nail techs",
    "h1": "How do nail techs get new clients?",
    "short": "Be easy to find by your actual work, close to where clients live. On My Nail Connection, your free profile and gallery show up when clients search the Gallery by shape, type, style and distance. Post Available now when you have an opening, reply to client requests, and keep your own booking. No commission and no per-booking fee, ever.",
    "sections": [
      ("Get found by your work",
       ["Post your sets and tag them by shape, type and style. Clients searching those filters, near you, see your work first-hand.",
        "Photos are free, up to 50 a month, and they never expire."]),
      ("Fill openings fast",
       ["Have a gap today? Post <b>Available now</b> with an end time and a note, and your work glows in the Gallery for clients looking right now.",
        "Clients post what they need and when. Reply <b>Interested</b> and they get your profile and your Call, Text or Book button.",
        "Set how far you travel, 10, 25 or 50 miles or your whole state, and get a notification when a request lands within reach."]),
      ("Keep what you earn",
       ["Free to join and free to stay. Your profile, gallery, place in the Gallery, Available now posts and your own booking link cost nothing.",
        "No commission, no per-booking fee, and your clients are never charged to book you.",
        "Booking your way: add the link you already use, take calls and texts, or, if you do not have booking yet, use the booking built into My Nail Connection."]),
    ],
    "faq": [
      ("Is My Nail Connection free for nail techs?", "Yes. It is free to join and free to stay. No booking system yet? We do that too, built in."),
      ("Does My Nail Connection take a commission?", "No. There is no commission and no per-booking fee, ever, and your clients are never charged to book you."),
      ("Do I have to stop using Instagram?", "No. My Nail Connection is one more place clients find you, searchable by your look and how close you are."),
      ("How many photos can I post?", "Up to 50 a month, free, and they never expire."),
      ("Is it only for nails?", "Yes. It is built for nail techs specifically. Nails only."),
    ],
  },
  {
    "slug": "vagaro-styleseat-glossgenius",
    "title": "Already on Vagaro, StyleSeat or GlossGenius?",
    "meta": "Keep the booking system you use. Add your Vagaro, StyleSeat or GlossGenius link to a free My Nail Connection profile and get found by clients searching your look.",
    "eyebrow": "For nail techs",
    "h1": "I already book through Vagaro, StyleSeat or GlossGenius. Can I still use My Nail Connection?",
    "short": "Yes, and it costs nothing. Add your booking link to your free My Nail Connection profile, and a Book Now button appears that sends clients straight to your existing system. You keep your calendar and your clients. My Nail Connection adds a searchable portfolio, so new clients find you by your work and how close you are.",
    "sections": [
      ("How it works",
       ["Make your free profile and post your sets, tagged by shape, type and style.",
        "Add your Vagaro, StyleSeat or GlossGenius link. A Book Now button shows on your profile.",
        "Clients find your work in the Gallery, tap Book Now, and book in the system you already use."]),
      ("What you get on top of your booking app",
       ["A place in a Gallery that clients search by look and distance, not just by your name.",
        "Available now posts to fill a gap today, and client requests you can reply to.",
        "No commission and no per-booking fee. Your clients are never charged to book you."]),
    ],
    "faq": [
      ("Does adding my booking link cost anything?", "No. Adding an external booking link is free, along with your profile, gallery and Available now posts."),
      ("Will my clients have to make a new account to book?", "No. Book Now sends them to your existing booking system, where they book the way they already do."),
      ("Can I use My Nail Connection's booking instead?", "Yes, if you ever want to. My Nail Connection has booking built in."),
      ("Does My Nail Connection take a cut of my bookings?", "No. No commission and no per-booking fee, ever."),
    ],
  },
  {
    "slug": "best-apps-to-find-a-nail-tech",
    "title": "Best app to find a nail tech near you",
    "meta": "Booking apps and a nails-only gallery do different jobs. How to pick the right app to find a nail tech whose work you love, close to you.",
    "eyebrow": "For clients",
    "h1": "What's the best app to find a nail tech near me?",
    "short": "It depends on the job. If you already know your nail tech, use whatever she books through. If you are looking for a new one, use an app that shows real work first. My Nail Connection is a free, nails-only app: browse a Gallery of real sets by shape, style and distance, then book, call or text the tech. Clients never pay a booking fee.",
    "sections": [
      ("Two kinds of apps",
       ["<b>Booking and business apps</b> such as Vagaro, StyleSeat, GlossGenius, Booksy and Fresha run a beauty pro's calendar, payments and reminders, and several also let you search for pros. They cover many kinds of beauty work.",
        "<b>A nails-only discovery app</b> such as My Nail Connection is built for finding the right nail tech by her actual work, close to you, before you book."]),
      ("What to look for when you choose a new tech",
       ["Real photos of her own work, in the look you want.",
        "Filters for shape, type and style, not only a name search.",
        "Distance, so she is close enough for every fill.",
        "An easy way to reach her: book, call or text."]),
      ("Where My Nail Connection fits",
       ["Nails only, so every photo in the Gallery is nail work.",
        "Filter by shape, type, style and distance, and save the looks you love.",
        "See who has an opening today on the What's happening board.",
        "Free for clients, with no booking fees. A tech who already uses a booking app can add her link, and the Book Now button on her profile sends you there."]),
    ],
    "faq": [
      ("Is My Nail Connection free for clients?", "Yes. It is free for clients, with no booking fees."),
      ("Can I book a tech who uses Vagaro, StyleSeat or GlossGenius?", "Yes, if she has added her booking link to her profile. The Book Now button sends you to her booking page, where you book the way you already do."),
      ("Is there an app just for nails?", "Yes. My Nail Connection is built for nails only: nail techs and the clients looking for them."),
      ("Does it work outside Phoenix?", "Yes. Nail techs join from all over the US, and the Phoenix area has the most of them so far."),
    ],
  },
  {
    "slug": "salon-suite-nail-techs",
    "title": "Getting new clients when you rent a salon suite",
    "meta": "Renting a salon suite means no front desk sending clients your way. How suite nail techs get found by their work, for free, with no commission.",
    "eyebrow": "For nail techs",
    "h1": "I rent a salon suite. How do new clients find me?",
    "short": "In a salon suite there is no front desk sending walk-ins your way, so new clients have to find you. Put your real work where people search by look and distance. A free My Nail Connection profile and gallery shows your sets to clients nearby, lets you post Available now when you have an opening, and keeps your own booking link. No commission and no per-booking fee.",
    "sections": [
      ("Your gallery is your storefront",
       ["A suite gives you your own space, your own hours and your own prices. It also means every new client is yours to find.",
        "When someone is choosing a new nail tech, her work is the first thing they want to see. Put it where they are looking."]),
      ("What to set up",
       ["A free profile with your city, your styles and your sets. Photos are free, up to 50 a month, and they never expire.",
        "Tag every set by shape, type and style, so clients filtering for that look find you.",
        "Add your booking link if you use Vagaro, StyleSeat, GlossGenius or another app. A Book Now button sends clients straight to it.",
        "Choose Hide my street address if you would rather not show your suite's address on your public profile."]),
      ("Fill the gaps in your book",
       ["A client cancels? Post <b>Available now</b> with an end time, and your work glows in the Gallery for clients looking right now.",
        "Clients post what they need and when. Reply <b>Interested</b> and they get your profile and your Call, Text or Book button.",
        "Choose your reach, 10, 25 or 50 miles or your whole state, and get a notification when a request lands within it."]),
    ],
    "faq": [
      ("Does My Nail Connection cost anything for suite techs?", "No. It is free to join and free to stay. If you would like booking built in, we have that too."),
      ("Do I have to leave my booking app?", "No. Add your booking link and keep using the app you have. My Nail Connection adds a place for clients to find you by your work."),
      ("Will my suite address show?", "Only if you want it to. Turn on Hide my street address and clients see your city, not your street."),
      ("Does My Nail Connection take a commission?", "No. There is no commission and no per-booking fee, and your clients are never charged to book you."),
    ],
  },
  {
    "slug": "fill-a-cancellation",
    "title": "How to fill a last-minute cancellation",
    "meta": "A client canceled and your chair is empty today. Fill it fast with Available now on My Nail Connection, free, with no commission.",
    "eyebrow": "For nail techs",
    "h1": "A client canceled. How do I fill my chair today?",
    "short": "Post Available now with an end time and a short note. Your work lights up in the Gallery for clients looking right now, and you can tap Interested on clients nearby who already posted what they need. Free, no commission.",
    "sections": [
      ("The moment it happens",
       ["Post <b>Available now</b> with an end time and a note. Your work glows in the Gallery and on the What's happening board.",
        "Booked? Turn it off. Forget, and it ends at the time you set."]),
      ("Clients already asking",
       ["Clients post what they need, where and by when. Tap <b>Interested</b> and they get your Call, Text or Book button.",
        "Set your reach, 10, 25 or 50 miles or your whole state, and get a notification when a request lands nearby."]),
    ],
    "faq": [
      ("Does Available now cost anything?", "No. It is free, with no commission and no per-booking fee."),
      ("How long does it stay up?", "Until the end time you set, or until you turn it off."),
      ("Can I reach clients who already want an appointment?", "Yes. Tap Interested on their request and they get your profile and your Call, Text or Book button."),
    ],
  },
  {
    "slug": "booking",
    "title": "Simple booking for nail techs, built in",
    "meta": "Simple booking: everything you need, nothing you don't. Clients book your open times from your profile. No commission, no per-booking fee.",
    "eyebrow": "For nail techs",
    "h1": "No booking system yet? We do that too.",
    "short": "Simple booking: everything you need, nothing you don't. Clients see your open times on your profile and book. You get a notification and confirm it, or let it confirm itself. No commission, no per-booking fee, and never a charge to your clients.",
    "sections": [
      ("Set up in a minute",
       ["Add one service, with its name, length and price, and your weekly hours. Both start filled in with a common setup you can change."]),
      ("Then it runs itself",
       ["Bookings come in as requests you confirm, or confirm themselves if you prefer.",
        "A notification lands the moment someone books, and moving an appointment is a tap that tells everyone.",
        "Standing appointments hold real time on your calendar, and you can keep a private note on any booking."]),
      ("Already have booking?",
       ["Keep it. Add your Vagaro, StyleSeat or GlossGenius link and a Book Now button sends clients there, free."]),
    ],
    "faq": [
      ("How much is booking on My Nail Connection?", "Your first month is free and starts when you turn booking on. After that it is $10.99 a month."),
      ("Is there a commission or a fee per booking?", "No. No commission, no per-booking fee, and your clients are never charged to book you."),
      ("Do I have to use it?", "No. It is there if you want it. Your profile, gallery and your own booking link are free either way."),
    ],
  },
]

CSS = """
:root{--rose:#DEB3B5;--rose-dark:#A2636C;--link:#8A4F58;--rose-light:#F7E2E3;--cream:#FAF7F2;--ink:#141317;--muted:#6D6068;--border:#EBDDDA}
*{box-sizing:border-box}html,body{margin:0;padding:0}
body{font-family:'DM Sans',-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;color:var(--ink);background:var(--cream);line-height:1.65;-webkit-font-smoothing:antialiased}
a{color:var(--link)}
.top{display:flex;align-items:center;gap:10px;padding:14px 22px;max-width:760px;margin:0 auto}
.top a{display:flex;align-items:center;gap:10px;text-decoration:none;color:var(--ink);font-weight:600}
.top img{width:36px;height:36px}
.hero{background:linear-gradient(135deg,#F7E2E3 0%,#DEB3B5 100%);padding:44px 22px 40px}
.hero .in{max-width:760px;margin:0 auto}
.eyebrow{font-size:12px;letter-spacing:2px;text-transform:uppercase;color:var(--ink);font-weight:600;margin-bottom:10px}
h1{font-family:'Playfair Display',Georgia,serif;font-size:36px;line-height:1.2;margin:0;font-weight:600}
main{max-width:760px;margin:0 auto;padding:28px 22px 40px}
.short{background:#fff;border:1px solid var(--border);border-left:4px solid var(--rose-dark);border-radius:2px;padding:18px 20px;margin:0 0 28px;font-size:17px}
.short b{display:block;font-size:12px;letter-spacing:1.5px;text-transform:uppercase;color:var(--link);margin-bottom:6px}
h2{font-family:'Playfair Display',Georgia,serif;font-size:24px;margin:30px 0 10px;font-weight:600}
ul{padding-left:20px;margin:0}li{margin:0 0 8px}
.faq details{background:#fff;border:1px solid var(--border);border-radius:2px;padding:14px 16px;margin:0 0 10px}
.faq summary{font-weight:600;cursor:pointer}
.faq p{margin:10px 0 0}
.cta{margin:34px 0 0;padding:22px;background:var(--ink);color:#fff;border-radius:2px;text-align:center}
.cta p{margin:0 0 14px;font-size:17px}
.cta a{display:inline-block;margin:4px 6px;padding:11px 18px;background:var(--rose);color:var(--ink);text-decoration:none;font-weight:600;border-radius:2px;box-shadow:0 2px 0 var(--rose-dark)}
.cta a:hover{background:var(--rose-dark);color:#fff}
.more{margin:30px 0 0;font-size:15px}.more li{margin:0 0 6px}
footer{text-align:center;font-size:13px;color:var(--muted);padding:24px 22px 40px}
footer a{color:var(--muted)}
@media(max-width:560px){h1{font-size:28px}}
"""

def esc(s):
    return html.escape(s, quote=True)

def strip_tags(s):
    import re
    return re.sub(r"<[^>]+>", "", s)

def build(p):
    url = f"{SITE}/{p['slug']}.html"
    schema = {"@context": "https://schema.org", "@graph": [
        {"@type": "FAQPage", "@id": url + "#faq", "url": url,
         "mainEntity": [{"@type": "Question", "name": q,
                         "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in
                        [(p["h1"], strip_tags(p["short"]))] + p["faq"]]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "My Nail Connection", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": p["title"], "item": url}]},
    ]}
    secs = "\n".join(
        f"<h2>{esc(h)}</h2>\n<ul>\n" + "\n".join(f"<li>{li}</li>" for li in items) + "\n</ul>"
        for h, items in p["sections"])
    faq = "\n".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in p["faq"])
    others = "\n".join(f'<li><a href="/{o["slug"]}.html">{esc(o["h1"])}</a></li>' for o in PAGES if o is not p and (p.get("draft") or not o.get("draft")))
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(p['title'])} - My Nail Connection</title>
<meta name="description" content="{esc(p['meta'])}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{esc(p['title'])}">
<meta property="og:description" content="{esc(p['meta'])}">
<meta property="og:type" content="article">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/og-image-2026-09.png">
<meta property="og:site_name" content="My Nail Connection">
<meta property="og:image:alt" content="My Nail Connection, the app for finding nail techs by their real work">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600&family=DM+Sans:wght@400;600&display=swap" rel="stylesheet">
<style>{CSS}</style>
<script type="application/ld+json">
{json.dumps(schema, indent=2)}
</script>
<script src="/ga4.js" defer></script>
<script src="/visit.js" data-page="answer:{p['slug']}" defer></script>
</head>
<body>
<header class="top"><a href="/"><img src="/images/mncLogo-round-256.webp" width="36" height="36" alt="">My Nail Connection</a></header>
<section class="hero"><div class="in">
<div class="eyebrow">{esc(p['eyebrow'])}</div>
<h1>{esc(p['h1'])}</h1>
</div></section>
<main>
<p class="short"><b>Short answer</b>{p['short']}</p>
{secs}
<h2>Questions people ask</h2>
<div class="faq">
{faq}
</div>
<div class="cta">
<p>Get My Nail Connection, free on iPhone and Android.</p>
<a href="{APP_STORE}">App Store</a><a href="{PLAY}">Google Play</a><a href="/app/">Open on the web</a>
</div>
<div class="more"><b>More answers</b>
<ul>
{others}
<li><a href="/techs/">Nail techs on My Nail Connection, by city</a></li>
<li><a href="/tech-guide-v3.html">How it works, step by step, for nail techs</a></li>
</ul></div>
</main>
<footer><a href="/">Home</a> · <a href="/privacy.html">Privacy</a> · <a href="/terms.html">Terms</a> · <a href="/support.html">Support</a></footer>
</body>
</html>
"""

if __name__ == "__main__":
    for p in PAGES:
        out = pathlib.Path(p["slug"] + ".html")
        out.write_text(build(p), encoding="utf-8")
        print("wrote", out)
