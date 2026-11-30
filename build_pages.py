#!/usr/bin/env python3
"""KatchaSteak (Kalamazoo MI) — page generator.
Builds every public/*.html + style.css + sitemap.xml + robots.txt from the
fact set below. All copy traces to grounding.json sources; unsourced details
(hours firm-set, prices, phone) are omitted. Deterministic.
Run: python3 build_pages.py
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
PUB = os.path.join(HERE, "public")
os.makedirs(PUB, exist_ok=True)

SLUG = "katchasteak"
ORIGIN = "https://" + SLUG + "-demo.up.railway.app"
BUILT = "2026-11-30"

NAME = "KatchaSteak"
TAGLINE = "Made Bold. Served Fresh"
ADDR1 = "1324 Portage Street"
CITYST = "Kalamazoo, MI"
ZIP = "49001"
ADDR_FULL = ADDR1 + ", " + CITYST + " " + ZIP
GEO_LAT, GEO_LON = 42.2784028, -85.5700639
EMAIL = "info" + "@" + "katchasteak.com"
FB = "https://www.facebook.com/katchasteak/"
IG = "https://www.instagram.com/katchasteak/"
MAP_Q = "1324+Portage+Street,+Kalamazoo,+MI+49001"
MAP_EMBED = "https://www.google.com/maps?q=" + MAP_Q + "&output=embed"
MAP_LINK = "https://www.google.com/maps?q=" + MAP_Q
OPEN_DATE = "Friday, December 11, 2026"
OPEN_SHORT = "December 11, 2026"
PLANNED_HOURS = ("11 a.m. to 9 p.m. Tuesday through Thursday and 11 a.m. to 3 a.m. "
                 "Friday and Saturday")
PROTEINS = ["Beef", "Chicken", "Salmon", "Lamb", "Vegan"]

POSTAL_ADDR = "1324 Portage Street"
assert "49001" in ADDR_FULL

# ---------------------------------------------------------------- JSON-LD
def ld_restaurant():
    return {
        "@context": "https://schema.org", "@type": "Restaurant",
        "@id": ORIGIN + "/#restaurant",
        "name": NAME, "url": ORIGIN + "/",
        "image": ORIGIN + "/og.png",
        "description": ("Philadelphia-style cheesesteaks, hoagies and Philly "
                        "favorites. First permanent location opening "
                        + OPEN_DATE + " at " + ADDR1 + ", " + CITYST + "."),
        "menu": ORIGIN + "/menu",
        "address": {"@type": "PostalAddress", "streetAddress": POSTAL_ADDR,
                    "addressLocality": "Kalamazoo", "addressRegion": "MI",
                    "postalCode": ZIP, "addressCountry": "US"},
        "geo": {"@type": "GeoCoordinates", "latitude": GEO_LAT, "longitude": GEO_LON},
        "hasMap": MAP_LINK,
        "priceRange": "$",
        "servesCuisine": ["Cheesesteaks", "Hoagies", "American"],
        "sameAs": [FB, IG],
    }

def ld_faq():
    qa = [
        ("When does KatchaSteak open?",
         "The grand opening is " + OPEN_DATE + ", at " + ADDR_FULL + "."),
        ("Where is KatchaSteak located?",
         ADDR1 + ", " + CITYST + " " + ZIP + " — the Washington Square area near downtown Kalamazoo."),
        ("Will there be vegan options?",
         "Yes. Cheesesteaks are built with beef, chicken, salmon, lamb, or a vegan filling."),
        ("What are the hours?",
         "The chefs have shared planned hours of " + PLANNED_HOURS + ". Opening-week hours will be confirmed before the doors open."),
    ]
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                           "acceptedAnswer": {"@type": "Answer", "text": a}}
                          for q, a in qa]}

def ld_menu():
    def item(n):
        return {"@type": "MenuItem", "name": n}
    return {
        "@context": "https://schema.org", "@type": "RestaurantMenu",
        "name": NAME + " Menu", "url": ORIGIN + "/menu",
        "inRestaurant": {"@type": "Restaurant", "name": NAME},
        "hasMenuSection": [
            {"@type": "MenuSection", "name": "Cheesesteaks",
             "description": "Built Philly-style — beef, chicken, salmon, lamb, or vegan.",
             "hasMenuItem": [item(p + " cheesesteak") for p in PROTEINS]},
            {"@type": "MenuSection", "name": "Hoagies",
             "description": "Philly-style hoagies, piled high."},
            {"@type": "MenuSection", "name": "Philly Favorites",
             "description": ("Tastykake snack foods, Herr's potato chips, and "
                             "Italian water ice.")},
        ],
    }

def ld_service(name, stype, desc):
    return {
        "@context": "https://schema.org", "@type": "Service",
        "name": name, "serviceType": stype, "description": desc,
        "url": ORIGIN + "/",
        "provider": {"@type": "Restaurant", "name": NAME,
                     "address": {"@type": "PostalAddress",
                                 "streetAddress": POSTAL_ADDR,
                                 "addressLocality": "Kalamazoo",
                                 "addressRegion": "MI", "postalCode": ZIP,
                                 "addressCountry": "US"}},
        "areaServed": {"@type": "City", "name": "Kalamazoo"},
    }

def ld_crumb(trail):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1,
                                 "name": n, "item": ORIGIN + "/" + p}
                                for i, (n, p) in enumerate(trail)] + []}

# ---------------------------------------------------------------- page shell
NAV = [("Menu", "/menu"), ("Cheesesteaks", "/cheesesteaks"),
       ("Hoagies", "/hoagies"), ("Our Story", "/the-story"),
       ("Contact", "/contact")]

def head(title, desc, path, extra_ld=()):
    ld = "\n".join(
        '<script type="application/ld+json">\n'
        + json.dumps(x, indent=1, ensure_ascii=False)
        + '\n</script>' for x in extra_ld)
    return (
        '<!doctype html>\n'
        '<!-- BUILT-' + BUILT + ' -->\n'
        '<html lang="en">\n<head>\n'
        '<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        '<title>' + title + '</title>\n'
        '<meta name="description" content="' + desc + '">\n'
        '<meta name="robots" content="noindex, nofollow">\n'
        '<link rel="canonical" href="' + ORIGIN + path + '">\n'
        '<link rel="icon" href="/favicon.svg" type="image/svg+xml">\n'
        '<meta property="og:type" content="website">\n'
        '<meta property="og:title" content="' + title + '">\n'
        '<meta property="og:description" content="' + desc + '">\n'
        '<meta property="og:url" content="' + ORIGIN + path + '">\n'
        '<meta property="og:image" content="' + ORIGIN + '/og.png">\n'
        '<meta property="og:site_name" content="' + NAME + '">\n'
        '<meta name="twitter:card" content="summary_large_image">\n'
        '<link rel="stylesheet" href="/style.css">\n'
        + ld + '\n</head>\n<body>\n'
        '<a class="skip" href="#main">Skip to content</a>\n'
        '<header class="topbar">\n'
        '  <a class="word" href="/"><span>Katcha</span><span class="st">Steak</span></a>\n'
        '  <nav aria-label="Main">\n    '
        + '\n    '.join(
            ('<a class="on" href="' + p + '">' + n + '</a>' if path == p
             else '<a href="' + p + '">' + n + '</a>')
            for n, p in NAV)
        + '\n  </nav>\n</header>\n<main id="main">\n')

FOOTER = (
    '</main>\n'
    '<footer>\n'
    '  <div class="fgrid">\n'
    '    <div class="fbrand"><span class="word">Katcha<span class="st">Steak</span></span>'
    '<p>' + TAGLINE + '. Philly-style cheesesteaks, hoagies and the Pennsylvania pantry — '
    'now with a front door of its own.</p></div>\n'
    '    <div><h3>Find us</h3><address>' + ADDR_FULL + '</address>'
    '<p><a href="' + MAP_LINK + '">Get directions</a></p></div>\n'
    '    <div><h3>Talk to us</h3><p><a href="mailto:' + EMAIL + '">' + EMAIL + '</a></p>'
    '<p><a href="' + FB + '">Facebook</a> · <a href="' + IG + '">Instagram</a></p></div>\n'
    '    <div><h3>Opening team</h3><p>We’re hiring for opening day — '
    '<a href="/contact">tell us about yourself</a>.</p></div>\n'
    '  </div>\n'
    '  <div class="footline"><span>© 2026 ' + NAME + ' · ' + ADDR_FULL + '</span>'
    '<span><a href="/privacy">Privacy</a></span></div>\n'
    '</footer>\n</body>\n</html>\n')

def page(path, title, desc, body, lds=()):
    html = head(title, desc, path, lds) + body + FOOTER
    with open(os.path.join(PUB, path.strip("/") + ".html" if path != "/" else "index.html"),
              "w", encoding="utf-8") as f:
        f.write(html)

CTA = ('<section class="ctaband"><div class="wrap narrow">\n'
       '  <p class="ctat">Hungry already? See what’s coming through the doors.</p>\n'
       '  <p class="ctas"><a class="btn" href="/menu">See the menu</a> '
       '<a class="btn ghost" href="/contact">Ask us anything</a></p>\n'
       '</div></section>')

# ---------------------------------------------------------------- index
index_body = (
    '<section class="hero"><div class="wrap">\n'
    '  <p class="kicker">Philly-style cheesesteaks · hoagies · Kalamazoo, Michigan</p>\n'
    '  <h1>' + TAGLINE + '.</h1>\n'
    '  <p class="lede">KatchaSteak — the cheesesteak pop-up Kalamazoo kept chasing — is '
    'putting down a front door. Our first permanent shop opens <strong>' + OPEN_DATE +
    '</strong> at ' + ADDR1 + ', near downtown.</p>\n'
    '  <p class="btnrow"><a class="btn" href="/menu">See the menu</a> '
    '<a class="btn ghost" href="' + MAP_LINK + '">Get directions</a></p>\n'
    '  <p class="datechip">Grand opening · Dec 11</p>\n'
    '</div></section>\n'
    '<section class="board"><div class="wrap cards">\n'
    '  <a class="card" href="/cheesesteaks"><h2>Cheesesteaks</h2>'
    '<p>Built Philly-style with beef, chicken, salmon, lamb — or fully vegan.</p>'
    '<span class="chiprow">' + ''.join('<span class="chip">' + p + '</span>' for p in PROTEINS) + '</span>'
    '<span class="more">Cheesesteak details →</span></a>\n'
    '  <a class="card" href="/hoagies"><h2>Hoagies</h2>'
    '<p>Philly-style hoagies, piled high with bold fixings.</p>'
    '<span class="more">Hoagie details →</span></a>\n'
    '  <a class="card" href="/hoagies#favorites"><h2>Philly Favorites</h2>'
    '<p>Tastykake snacks, Herr’s potato chips and Italian water ice — the Pennsylvania '
    'pantry, on the counter.</p><span class="more">See the pantry →</span></a>\n'
    '</div></section>\n'
    '<section class="strip"><div class="wrap narrow">\n'
    '  <p class="big">“It gives us our own identity. It gives us a home for '
    'customers.”</p>\n'
    '  <p class="attr">— chef Khalil Benn, on finally having a storefront</p>\n'
    '</div></section>\n'
    '<section class="story teaser"><div class="wrap split">\n'
    '  <div>\n    <p class="kicker dark">The crew</p>\n'
    '  <h2>From the griddles of Chester, Pa.</h2>\n'
    '  <p>Chef Khalil Benn grew up steps from the Philly cheesesteak counters, moved to '
    'Kalamazoo in 2025, and teamed up with Stanley Steppes to run pop-ups that kept '
    'selling out. Now the griddle has an address.</p>\n'
    '  <p><a class="txtny" href="/the-story">Read the full story →</a></p>\n'
    '  </div>\n'
    '  <ul class="factlist">\n'
    '    <li><span>Seats</span><b>Up to 30 diners, takeout-first</b></li>\n'
    '    <li><span>Space</span><b>Part of the old Soul Devine on Portage St, plus room for private gatherings</b></li>\n'
    '    <li><span>Sibling kitchen</span><b>Phence &amp; Post Catering — upscale Southern</b></li>\n'
    '  </ul>\n'
    '</div></section>\n'
    '<section class="opening"><div class="wrap split">\n'
    '  <div>\n    <p class="kicker dark">Mark your calendar</p>\n'
    '  <h2>Grand opening: ' + OPEN_DATE + '</h2>\n'
    '  <p>' + ADDR_FULL + ' — the Washington Square area near downtown Kalamazoo. '
    'Questions before opening day? <a href="/contact">Drop us a note</a> — we read '
    'every one.</p>\n'
    '  <p class="btnrow"><a class="btn" href="' + MAP_LINK + '">Open in Maps</a> '
    '<a class="btn ghost dark" href="/contact">Contact us</a></p>\n'
    '  </div>\n'
    '  <div class="mapwrap"><iframe title="Map to ' + NAME + ', ' + ADDR_FULL + '" '
    'src="' + MAP_EMBED + '" referrerpolicy="no-referrer-when-downgrade" '
    'allow="maps:sdk *"></iframe></div>\n'
    '</div></section>\n'
    + CTA)

page("/", "KatchaSteak — Philly-Style Cheesesteaks &amp; Hoagies, Kalamazoo MI",
     "KatchaSteak opens its first permanent cheesesteak shop " + OPEN_DATE + " at "
     + ADDR_FULL + ". Beef, chicken, salmon, lamb and vegan cheesesteaks, hoagies, "
     "Tastykake, Herr's chips and Italian water ice.",
     index_body, [ld_restaurant(), ld_faq()])

# ---------------------------------------------------------------- menu
menu_body = (
    '<section class="pagehead"><div class="wrap">\n'
    '  <p class="kicker">What’s coming through the doors</p>\n'
    '  <h1>The Menu</h1>\n'
    '  <p class="lede">The cheesesteaks that made the pop-ups sell out, the hoagies to go '
    'with, and a little corner of Pennsylvania.</p>\n'
    '</div></section>\n'
    '<section class="menusec"><div class="wrap">\n'
    '  <div class="menuboard">\n'
    '    <h2>Cheesesteaks</h2>\n'
    '    <p class="secnote">Five ways, all built to order on the griddle — Philly-style.</p>\n'
    '    <ul class="menurows">\n'
    '      <li><b>Beef cheesesteak</b><span>Chopped thin on the griddle, cheese melted in, piled into a grilled roll.</span></li>\n'
    '      <li><b>Chicken cheesesteak</b><span>Griddled chicken, the same cheese pull, the same roll.</span></li>\n'
    '      <li><b>Salmon cheesesteak</b><span>The one people order once and never stop ordering.</span></li>\n'
    '      <li><b>Lamb cheesesteak</b><span>Bold, savory, unafraid — true to the name.</span></li>\n'
    '      <li><b>Vegan cheesesteak</b><span>All the technique, none of the meat. Nobody’s afterthought.</span></li>\n'
    '    </ul>\n'
    '    <p class="seccta"><a class="txtny" href="/cheesesteaks">Cheesesteak details →</a></p>\n'
    '  </div>\n'
    '  <div class="menuboard">\n'
    '    <h2>Hoagies</h2>\n'
    '    <p class="secnote">Philly-style hoagies, piled high with fixings done right.</p>\n'
    '    <p class="seccta"><a class="txtny" href="/hoagies">Hoagie details →</a></p>\n'
    '  </div>\n'
    '  <div class="menuboard" id="favorites">\n'
    '    <h2>Philly Favorites</h2>\n'
    '    <p class="secnote">The Pennsylvania pantry on the counter: Tastykake snack foods, '
    'Herr’s potato chips, and Italian water ice — the sweet, fruit-flavored, '
    'semi-frozen treat.</p>\n'
    '    <p class="seccta"><a class="txtny" href="/hoagies#favorites">More on the pantry →</a></p>\n'
    '  </div>\n'
    '  <p class="menunote">Menu items and prices go up at the counter when we open — '
    'everything listed here is what the chefs have shared with the community so far.</p>\n'
    '</div></section>\n'
    + CTA)

page("/menu", "Menu — KatchaSteak, Kalamazoo MI",
     "Cheesesteaks five ways (beef, chicken, salmon, lamb, vegan), Philly-style hoagies, "
     "Tastykake, Herr's chips and Italian water ice at KatchaSteak, opening "
     + OPEN_SHORT + " at " + ADDR_FULL + ".",
     menu_body, [ld_menu(),
                 ld_crumb([("Home", ""), ("Menu", "menu")])])

# ---------------------------------------------------------------- cheesesteaks
ck_body = (
    '<section class="pagehead"><div class="wrap">\n'
    '  <p class="kicker">The main event</p>\n'
    '  <h1>Cheesesteaks, Done the Philly Way</h1>\n'
    '  <p class="lede">In Philadelphia the cheesesteak is serious business. KatchaSteak '
    'brings that seriousness to ' + CITYST + '.</p>\n'
    '</div></section>\n'
    '<section class="menusec"><div class="wrap">\n'
    '  <div class="menuboard wide">\n'
    '    <h2>Build it your way</h2>\n'
    '    <div class="chiprow big">' + ''.join('<span class="chip">' + p + '</span>' for p in PROTEINS) + '</div>\n'
    '    <p>Chef Khalil Benn learned this sandwich within sight of the Philadelphia '
    'counters — in Chester, Pa. At KatchaSteak the beef gets chopped thin on the '
    'griddle, the cheese melts into it, and the whole thing lands in a soft, grilled '
    'roll. Chicken, salmon and lamb get the same treatment, and the vegan build gets '
    'the same respect.</p>\n'
    '    <p class="secnote">Takeout-first, with seats for thirty when you want to sit '
    'and eat it dripping.</p>\n'
    '  </div>\n'
    '</div></section>\n'
    + CTA)

page("/cheesesteaks", "Cheesesteaks — KatchaSteak, Kalamazoo MI",
     "Beef, chicken, salmon, lamb and vegan cheesesteaks built Philly-style by a "
     "Chester, Pa. chef — at KatchaSteak, opening " + OPEN_SHORT + ", " + ADDR_FULL + ".",
     ck_body, [ld_service("Cheesesteaks", "Cheesesteaks",
                          "Beef, chicken, salmon, lamb and vegan cheesesteaks built Philly-style."),
               ld_crumb([("Home", ""), ("Menu", "menu"),
                         ("Cheesesteaks", "cheesesteaks")])])

# ---------------------------------------------------------------- hoagies
hg_body = (
    '<section class="pagehead"><div class="wrap">\n'
    '  <p class="kicker">Rolls and pantry</p>\n'
    '  <h1>Hoagies &amp; Philly Favorites</h1>\n'
    '  <p class="lede">Not everybody wants the griddle. Some people want the pantry.</p>\n'
    '</div></section>\n'
    '<section class="menusec"><div class="wrap">\n'
    '  <div class="menuboard wide">\n'
    '    <h2>Philly-style hoagies</h2>\n'
    '    <p>Long roll, bold fixings, piled high the way they come across southeastern '
    'Pennsylvania. Order it at the counter, eat it over the sink.</p>\n'
    '    <h2 id="favorites">The Pennsylvania pantry</h2>\n'
    '    <ul class="menurows">\n'
    '      <li><b>Tastykake</b><span>Snack cakes and pies from Philadelphia — the ones '
    'out-of-state Pennsylvanians dream about.</span></li>\n'
    '      <li><b>Herr’s potato chips</b><span>The Salisbury, Pa. standard, in the bag.</span></li>\n'
    '      <li><b>Italian water ice</b><span>The sweet, fruit-flavored, semi-frozen '
    'treat that Philadelphia calls by this name and everyone else gets wrong.</span></li>\n'
    '    </ul>\n'
    '    <p class="secnote">It’s the counter the chefs grew up standing at — now it '
    'stands at ' + ADDR1 + '.</p>\n'
    '  </div>\n'
    '</div></section>\n'
    + CTA)

page("/hoagies", "Hoagies &amp; Philly Favorites — KatchaSteak, Kalamazoo MI",
     "Philly-style hoagies plus Tastykake snacks, Herr's potato chips and Italian water "
     "ice — the Pennsylvania pantry at KatchaSteak, " + ADDR_FULL + ".",
     hg_body, [ld_service("Hoagies & Philly Favorites", "Hoagies",
                          "Philly-style hoagies plus Tastykake, Herr's chips and Italian water ice."),
               ld_crumb([("Home", ""), ("Menu", "menu"),
                         ("Hoagies & Philly Favorites", "hoagies")])])

# ---------------------------------------------------------------- story
story_body = (
    '<section class="pagehead"><div class="wrap">\n'
    '  <p class="kicker">Our story</p>\n'
    '  <h1>From Pop-Ups to a Front Door</h1>\n'
    '  <p class="lede">A Chester, Pa. chef, a Kalamazoo entrepreneur, and the cheesesteak '
    'that brought them together.</p>\n'
    '</div></section>\n'
    '<section class="story"><div class="wrap narrow">\n'
    '  <p>Khalil Benn grew up in Chester, Pa., close enough to Philadelphia to know '
    'exactly what a cheesesteak is supposed to taste like. He moved to Kalamazoo in '
    'August 2025 and teamed up with Stanley Steppes. As KatchaSteak, the two ran '
    'pop-ups and special events around town — and kept selling out.</p>\n'
    '  <blockquote>“When we did the pop-ups, just from the way that the community took '
    'to the products, I knew we had something. And I knew I had something that '
    'Kalamazoo would take to and like.” <cite>— Khalil Benn</cite></blockquote>\n'
    '  <p>The result is ' + ADDR1 + ': a refurbished corner of the old Soul Devine eatery '
    'where the two are building the brand’s first permanent home — seats for up to 30, '
    'takeout out the wazoo, and space to host small gatherings. About six people make '
    'the opening team, and we’re still hiring.</p>\n'
    '  <p>The menus go well beyond the cheesesteak: hoagies, Tastykake snacks, Herr’s '
    'potato chips and Italian water ice — a little shipment of home.</p>\n'
    '  <p>Planned hours, shared with the community before opening: ' + PLANNED_HOURS + '. '
    'Expect the details to firm up the week before we open.</p>\n'
    '  <blockquote>“We want to take Katcha Steak and become a national brand.” '
    '<cite>— Stanley Steppes</cite></blockquote>\n'
    '  <p>The two also run Phence &amp; Post Catering, their upscale Southern-cuisine '
    'catering company. KatchaSteak opens ' + OPEN_DATE + '.</p>\n'
    '</div></section>\n'
    + CTA)

page("/the-story", "Our Story — KatchaSteak, Kalamazoo MI",
     "Chef Khalil Benn (Chester, Pa.) and Stanley Steppes turned a sold-out Kalamazoo "
     "cheesesteak pop-up into a permanent shop at " + ADDR_FULL + ", opening "
     + OPEN_SHORT + ".",
     story_body, [ld_crumb([("Home", ""), ("Our Story", "the-story")])])

# ---------------------------------------------------------------- contact
contact_body = (
    '<section class="pagehead"><div class="wrap">\n'
    '  <p class="kicker">Talk to us</p>\n'
    '  <h1>Contact &amp; Directions</h1>\n'
    '  <p class="lede">Grand opening ' + OPEN_DATE + ', ' + ADDR_FULL + '. '
    'Email, form, or Facebook — all three reach us.</p>\n'
    '</div></section>\n'
    '<section class="contactsec"><div class="wrap split">\n'
    '  <form class="cform" method="post" action="/contact">\n'
    '    <label for="f-name">Your name</label>\n'
    '    <input id="f-name" name="name" maxlength="120" required>\n'
    '    <label for="f-contact">Email or phone</label>\n'
    '    <input id="f-contact" name="contact" maxlength="160" required>\n'
    '    <label for="f-msg">Message</label>\n'
    '    <textarea id="f-msg" name="message" rows="6" required placeholder="Opening-day question, private event, job application…"></textarea>\n'
    '    <p><button class="btn" type="submit">Send it</button></p>\n'
    '  </form>\n'
    '  <div class="findus">\n'
    '    <h2>Find the shop</h2>\n'
    '    <address>' + ADDR_FULL + '</address>\n'
    '    <p><a class="txtny" href="' + MAP_LINK + '">Open in Google Maps →</a></p>\n'
    '    <h2>Other lines</h2>\n'
    '    <p><a href="mailto:' + EMAIL + '">' + EMAIL + '</a></p>\n'
    '    <p><a href="' + FB + '">Facebook</a> · <a href="' + IG + '">Instagram</a></p>\n'
    '    <h2>Join the opening team</h2>\n'
    '    <p>We’re hiring for ' + OPEN_SHORT + '. Say hello above and we’ll call it back.</p>\n'
    '  </div>\n'
    '</div></section>\n'
    '<section class="openmap"><div class="wrap mapwrap tall">\n'
    '  <iframe title="Map to ' + NAME + ', ' + ADDR_FULL + '" src="' + MAP_EMBED + '" '
    'referrerpolicy="no-referrer-when-downgrade" allow="maps:sdk *"></iframe>\n'
    '</div></section>\n')

page("/contact", "Contact &amp; Directions — KatchaSteak, Kalamazoo MI",
     "Contact KatchaSteak — grand opening " + OPEN_DATE + " at " + ADDR_FULL +
     ". Email " + EMAIL + ", send the form, or find us on Facebook and Instagram.",
     contact_body, [ld_crumb([("Home", ""), ("Contact", "contact")])])

# ---------------------------------------------------------------- privacy
privacy_body = (
    '<section class="pagehead"><div class="wrap">\n'
    '  <p class="kicker">House rules</p>\n'
    '  <h1>Privacy</h1>\n'
    '</div></section>\n'
    '<section class="prose"><div class="wrap narrow">\n'
    '  <p>This site collects as little as possible. Here is everything it does.</p>\n'
    '  <h2>The contact form</h2>\n'
    '  <p>What you type into the form — your name, your email or phone, and your '
    'message — is delivered straight to the shop inbox at ' + EMAIL + ' so a human '
    'can answer you. It is used for nothing else.</p>\n'
    '  <h2>No cookies, no trackers</h2>\n'
    '  <p>This site sets no cookies and loads no third-party analytics or advertising '
    'scripts. The on-screen map is a standard Google Maps embed; while it is visible, '
    'Google may set its own cookies under its own policy.</p>\n'
    '  <h2>Questions</h2>\n'
    '  <p>Email <a href="mailto:' + EMAIL + '">' + EMAIL + '</a> and ask.</p>\n'
    '</div></section>\n')

page("/privacy", "Privacy Policy — KatchaSteak, Kalamazoo MI",
     "How KatchaSteak's website handles the contact form: form notes go to the shop "
     "inbox; no cookies and no third-party trackers on this site.",
     privacy_body, [ld_crumb([("Home", ""), ("Privacy", "privacy")])])

# ---------------------------------------------------------------- 404 + thanks
nf_body = (
    '<section class="nf"><div class="wrap narrow">\n'
    '  <p class="kicker">Page not found</p>\n'
    '  <h1>That one’s not on the board.</h1>\n'
    '  <p class="lede">The page you wanted isn’t here — the cheesesteaks are.</p>\n'
    '  <p class="btnrow"><a class="btn" href="/">Back home</a> '
    '<a class="btn ghost" href="/menu">See the menu</a></p>\n'
    '</div></section>\n')
page("/404", "Page not found — KatchaSteak, Kalamazoo MI",
     "That page isn't here. KatchaSteak — Philly-style cheesesteaks and hoagies, "
     "opening " + OPEN_SHORT + " at " + ADDR_FULL + ".", nf_body)

th_body = (
    '<section class="nf"><div class="wrap narrow">\n'
    '  <p class="kicker">Message sent</p>\n'
    '  <h1>Got it — thank you.</h1>\n'
    '  <p class="lede">Your note is on its way to the shop inbox. We’ll get back to you '
    'at the email or number you left us.</p>\n'
    '  <p class="btnrow"><a class="btn" href="/">Back home</a> '
    '<a class="btn ghost" href="/menu">See the menu while you wait</a></p>\n'
    '</div></section>\n')
page("/thanks", "Message sent — KatchaSteak, Kalamazoo MI",
     "Thanks for reaching out to KatchaSteak — we'll reply soon.", th_body)

# ---------------------------------------------------------------- style.css
CSS = """:root{
  --griddle:#171310; --char:#241d15; --mustard:#e59f3c; --tomato:#b9381f;
  --cream:#f6efe1; --paper:#fbf6ea; --ink:#221b13; --line:#d9cdb8; --mist:#8d8171;
  --font:ui-sans-serif,-apple-system,"Segoe UI","Helvetica Neue",Helvetica,Arial,sans-serif;
}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:var(--font);color:var(--ink);background:var(--paper);line-height:1.6;
  -webkit-font-smoothing:antialiased}
a{color:var(--tomato)}
.wrap{max-width:1080px;margin:0 auto;padding:0 24px}
.narrow{max-width:720px}
address{font-style:normal}
.skip{position:absolute;left:-9999px;top:0;background:var(--mustard);color:#1c1509;
  font-weight:800;padding:10px 18px;border-radius:0 0 10px 0;z-index:30;text-decoration:none}
.skip:focus{left:0}
/* header */
.topbar{position:sticky;top:0;z-index:20;display:flex;align-items:center;
  justify-content:space-between;gap:16px;background:var(--griddle);
  border-bottom:3px solid var(--mustard);padding:14px 24px}
.word{font-size:26px;font-weight:900;letter-spacing:-.01em;color:var(--cream);
  text-decoration:none}
.word .st{color:var(--mustard)}
.topbar nav{display:flex;gap:6px;flex-wrap:wrap}
.topbar nav a{color:#cbbfa9;text-decoration:none;font-size:13px;font-weight:700;
  letter-spacing:.12em;text-transform:uppercase;padding:8px 10px;border-radius:6px}
.topbar nav a:hover{color:var(--cream);background:#2c241a}
.topbar nav a.on{color:var(--griddle);background:var(--mustard)}
/* hero */
.hero{background:linear-gradient(180deg,var(--griddle) 0%,#2b2116 100%);color:var(--cream);
  border-bottom:1px solid #3a2f21;padding:84px 24px 72px;position:relative}
.kicker{font-size:13px;font-weight:800;letter-spacing:.22em;text-transform:uppercase;
  color:var(--mustard);margin-bottom:18px}
.kicker.dark{color:var(--tomato)}
.hero h1{font-size:clamp(44px,7.2vw,84px);line-height:1.02;letter-spacing:-.02em;
  font-weight:900;text-transform:uppercase;margin-bottom:22px}
.hero .lede{font-size:19px;max-width:640px;color:#e9decb;margin-bottom:28px}
.btn{display:inline-block;background:var(--mustard);color:#1c1509;font-weight:800;
  letter-spacing:.04em;text-decoration:none;padding:14px 26px;border-radius:10px;
  border:2px solid var(--mustard);font-size:15px;cursor:text}
a.btn,button.btn{cursor:pointer}
.btn.ghost{background:transparent;color:var(--cream);border-color:#6b5c46}
.btn.ghost.dark{color:var(--ink);border-color:#b7a685}
.btnrow{display:flex;gap:14px;flex-wrap:wrap}
.datechip{display:inline-block;margin-top:26px;background:var(--tomato);color:#fff;
  font-weight:800;font-size:13px;letter-spacing:.18em;text-transform:uppercase;
  padding:8px 16px;border-radius:999px}
/* cards */
.board{background:var(--cream);padding:56px 0;border-bottom:1px solid var(--line)}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:22px}
.card{display:block;background:var(--paper);border:1px solid var(--line);
  border-top:4px double var(--mustard);border-radius:12px;padding:26px 24px;
  text-decoration:none;color:var(--ink)}
.card:hover{border-color:var(--mustard);transform:translateY(-2px)}
.card h2{font-size:24px;text-transform:uppercase;letter-spacing:.02em;margin-bottom:10px}
.card p{color:#4c4232;font-size:15px;margin-bottom:14px}
.more{font-size:13px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;
  color:var(--tomato)}
.chiprow{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:14px}
.chip{border:1.5px solid var(--mustard);color:#7a5a1e;font-size:12px;font-weight:800;
  letter-spacing:.1em;text-transform:uppercase;padding:4px 10px;border-radius:999px}
.chiprow.big .chip{font-size:14px;padding:7px 16px}
/* quote strip */
.strip{background:var(--char);color:var(--cream);padding:64px 24px;text-align:center}
.big{font-size:clamp(22px,3.4vw,34px);font-weight:800;line-height:1.3;letter-spacing:-.01em}
.attr{margin-top:14px;color:var(--mustard);font-size:14px;letter-spacing:.08em;
  text-transform:uppercase;font-weight:700}
/* story teaser */
.story.teaser{background:var(--paper);padding:64px 0;border-bottom:1px solid var(--line)}
.split{display:grid;grid-template-columns:1.15fr 1fr;gap:40px;align-items:center}
h2{font-size:clamp(26px,3.4vw,38px);letter-spacing:-.01em;line-height:1.12;
  text-transform:uppercase;margin-bottom:16px}
.split p{margin-bottom:16px;color:#413828}
.txtny{font-weight:800;text-decoration:none}
.factlist{list-style:none;background:var(--cream);border:1px solid var(--line);
  border-radius:12px;padding:8px 22px}
.factlist li{padding:14px 0;border-bottom:1px solid var(--line)}
.factlist li:last-child{border-bottom:0}
.factlist span{display:block;font-size:12px;font-weight:800;letter-spacing:.16em;
  text-transform:uppercase;color:var(--tomato);margin-bottom:4px}
/* opening */
.opening{background:var(--cream);padding:64px 0}
.opening p{color:#413828;margin-bottom:16px}
.mapwrap{border:1px solid var(--line);border-radius:12px;overflow:hidden;min-height:300px;
  background:#e7dfcd}
.mapwrap iframe{width:100%;height:100%;min-height:300px;border:0;display:block}
.mapwrap.tall{margin:0 auto 56px;max-width:1080px}
.mapwrap.tall iframe{min-height:380px}
/* cta band */
.ctaband{background:var(--griddle);border-top:3px solid var(--mustard);
  padding:52px 24px;text-align:center}
.ctat{color:var(--cream);font-size:22px;font-weight:800;margin-bottom:22px;letter-spacing:-.01em}
.ctas{display:flex;gap:14px;justify-content:center;flex-wrap:wrap}
/* page heads + menu */
.pagehead{background:linear-gradient(180deg,var(--griddle),#2b2116);color:var(--cream);
  padding:64px 24px 54px;border-bottom:1px solid #3a2f21}
.pagehead h1{font-size:clamp(38px,6vw,68px);text-transform:uppercase;line-height:1.04;
  letter-spacing:-.02em;font-weight:900;margin-bottom:18px}
.pagehead .lede{color:#e9decb;font-size:18px;max-width:640px}
.menusec{padding:56px 0 28px;background:var(--paper)}
.menuboard{background:var(--cream);border:1px solid var(--line);
  border-top:6px double var(--mustard);border-radius:12px;padding:32px 30px;margin-bottom:26px}
.menuboard.wide{padding:36px 34px}
.menuboard h2{font-size:clamp(22px,2.6vw,30px)}
.secnote{color:#5a4f3b;margin-bottom:18px}
.menurows{list-style:none;margin:6px 0 18px}
.menurows li{display:grid;grid-template-columns:230px 1fr;gap:20px;padding:14px 0;
  border-bottom:1px dashed var(--line)}
.menurows li:last-child{border-bottom:0}
.menurows b{font-size:17px}
.menurows span{color:#544a36;font-size:15px}
.menunote{color:var(--mist);font-size:13.5px;margin-top:10px}
/* story */
.story{background:var(--paper);padding:56px 0}
.story p{margin-bottom:20px;font-size:16.5px;color:#33291b}
blockquote{background:var(--cream);border-left:5px solid var(--mustard);
  padding:22px 26px;border-radius:0 12px 12px 0;margin:26px 0;font-size:19px;
  font-weight:700;line-height:1.45;color:var(--ink)}
blockquote cite{display:block;margin-top:10px;font-size:13px;font-weight:800;
  letter-spacing:.12em;text-transform:uppercase;color:var(--tomato);font-style:normal}
/* contact */
.contactsec{background:var(--paper);padding:56px 0 36px}
.cform{background:var(--cream);border:1px solid var(--line);border-top:6px double var(--tomato);
  border-radius:12px;padding:30px 28px}
.cform label{display:block;font-size:12px;font-weight:800;letter-spacing:.14em;
  text-transform:uppercase;color:#6b5f49;margin:14px 0 6px}
.cform label:first-of-type{margin-top:0}
.cform input,.cform textarea{width:100%;padding:12px 14px;font:inherit;font-size:15px;
  border:1.5px solid var(--line);border-radius:8px;background:var(--paper);color:var(--ink)}
.cform input:focus,.cform textarea:focus{outline:2px solid var(--mustard);border-color:var(--mustard)}
.cform .btn{margin-top:20px}
.findus{padding:8px 4px}
.findus h2{font-size:19px;margin:22px 0 8px}
.findus h2:first-child{margin-top:0}
.findus address{font-size:17px;font-weight:700;margin-bottom:8px}
.findus p{margin-bottom:10px;color:#413828}
/* prose */
.prose{background:var(--paper);padding:48px 0 64px}
.prose p{margin-bottom:18px;font-size:16px;color:#33291b}
.prose h2{font-size:22px;margin:30px 0 10px}
/* 404/thanks */
.nf{background:linear-gradient(180deg,var(--griddle),#2b2116);color:var(--cream);
  padding:110px 24px;text-align:center}
.nf h1{font-size:clamp(36px,6vw,64px);text-transform:uppercase;line-height:1.05;
  font-weight:900;margin-bottom:18px}
.nf .lede{color:#e9decb;font-size:18px;margin-bottom:30px}
/* footer */
footer{background:var(--griddle);color:#cbbfa9;padding:56px 24px 26px;
  border-top:3px solid var(--mustard)}
.fgrid{max-width:1080px;margin:0 auto 34px;display:grid;
  grid-template-columns:1.3fr 1fr 1fr 1fr;gap:32px}
.fbrand p{font-size:14px;margin-top:12px;color:#a2937b}
footer h3{color:var(--cream);font-size:13px;letter-spacing:.16em;text-transform:uppercase;
  margin-bottom:12px}
footer p,footer address{font-size:14.5px;margin-bottom:8px}
footer a{color:var(--mustard);text-decoration:none}
footer a:hover{text-decoration:underline}
.footline{max-width:1080px;margin:0 auto;display:flex;justify-content:space-between;
  gap:16px;flex-wrap:wrap;border-top:1px solid #352c20;padding-top:18px;
  font-size:13px;color:#8d8171}
@media (max-width:860px){
  .split{grid-template-columns:1fr}
  .fgrid{grid-template-columns:1fr 1fr}
  .menurows li{grid-template-columns:1fr;gap:4px}
  .topbar{flex-direction:column}
}
@media (max-width:540px){
  .fgrid{grid-template-columns:1fr}
  .hero{padding:64px 20px 56px}
}
"""
with open(os.path.join(PUB, "style.css"), "w", encoding="utf-8") as f:
    f.write(CSS)

# ---------------------------------------------------------------- sitemap/robots
PAGES = ["/", "/menu", "/cheesesteaks", "/hoagies", "/the-story",
         "/contact", "/privacy"]
urls = "\n".join(
    '  <url><loc>' + ORIGIN + p + '</loc><lastmod>' + BUILT + '</lastmod></url>'
    for p in PAGES)
with open(os.path.join(PUB, "sitemap.xml"), "w", encoding="utf-8") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + urls + '\n</urlset>\n')
with open(os.path.join(PUB, "robots.txt"), "w", encoding="utf-8") as f:
    f.write("User-agent: *\nAllow: /\nDisallow: /open\nDisallow: /pixel.gif\n\n"
            "Sitemap: " + ORIGIN + "/sitemap.xml\n")

print("BUILD OK —",
      len(os.listdir(PUB)), "files in public/")
