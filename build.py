# -*- coding: utf-8 -*-
"""Генератор статического SEO-прототипа metodika-coffee.ru.
Один шаблон + данные -> страницы (главная, внутренние, 10 напитков, 5 статей блога)
+ SEO-слой: canonical/OG/robots, JSON-LD (LocalBusiness, Breadcrumb, Menu, MenuItem,
FAQPage, AggregateRating), sitemap.xml, robots.txt.
Запуск: python3 build.py"""
import os, json, html as _html

OUT = os.path.dirname(os.path.abspath(__file__))

# ---- КОНФИГ ----
SITE_URL = "https://metodika-coffee.ru"     # боевой домен (canonical/sitemap/schema)
NOINDEX = True                               # демо на github.io: не индексировать. На проде -> False
BUILD_DATE = "2026-06-21"
PAGES = []                                   # собираем URL для sitemap

BRAND = dict(
    name="Методика", tagline="кофейня · Люблино",
    phone="+7 919 761-03-08", phone_href="+79197610308",
    addr="Люблинская ул., 76, корп. 2, Москва", metro="м. Братиславская · ЖК «Люблинский парк»",
    hours="Ежедневно 8:00–22:00",
    route="https://yandex.ru/maps/org/metodika/136619877108/",
    gis="https://2gis.ru/moscow/search/Методика%20кофе%20Люблинская%2076",
    rating="5,0", reviews="125", lat=55.6636, lon=37.7325, postal="109559",
)

NAV = [("menu/","Меню"),("zavtraki/","Завтраки"),
       ("dostavka/","Доставка"),("about/","О кофейне"),("otzyvy/","Отзывы"),
       ("kontakty/","Контакты"),("blog/","Блог")]


def esc(s):
    return _html.escape(str(s), quote=True)


def ld(obj):
    return '<script type="application/ld+json">%s</script>' % json.dumps(obj, ensure_ascii=False)


def price_num(s):
    n = ""
    for ch in s:
        if ch.isdigit():
            n += ch
        elif n:
            break
    return int(n) if n else None


# ---------- SCHEMA ----------
def ld_localbusiness():
    return ld({
        "@context": "https://schema.org", "@type": "CafeOrCoffeeShop",
        "name": "Методика", "url": SITE_URL + "/", "telephone": "+79197610308",
        "priceRange": "₽₽", "servesCuisine": ["Кофе", "Спешелти-кофе", "Завтраки", "Десерты"],
        "address": {"@type": "PostalAddress", "streetAddress": "Люблинская ул., 76, корп. 2",
                    "addressLocality": "Москва", "postalCode": BRAND["postal"], "addressCountry": "RU"},
        "geo": {"@type": "GeoCoordinates", "latitude": BRAND["lat"], "longitude": BRAND["lon"]},
        "openingHoursSpecification": [{"@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"],
            "opens": "08:00", "closes": "22:00"}],
        "aggregateRating": {"@type": "AggregateRating", "ratingValue": "5.0",
                            "reviewCount": "125", "bestRating": "5", "worstRating": "1"},
        "hasMap": BRAND["route"], "sameAs": [BRAND["route"], BRAND["gis"]],
    })


def ld_breadcrumb(pairs):
    return ld({"@context": "https://schema.org", "@type": "BreadcrumbList",
        "itemListElement": [{"@type": "ListItem", "position": i+1, "name": n,
            "item": SITE_URL + p} for i, (n, p) in enumerate(pairs)]})


def ld_faq(qa):
    return ld({"@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q,
            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qa]})


def ld_menuitem(d):
    return ld({"@context": "https://schema.org", "@type": "MenuItem",
        "name": d["name"], "description": d["short"],
        "offers": {"@type": "Offer", "price": d["price"], "priceCurrency": "RUB",
                   "availability": "https://schema.org/InStock"}})


def ld_article(title, desc, path):
    return ld({"@context": "https://schema.org", "@type": "Article", "headline": title,
        "description": desc, "datePublished": BUILD_DATE, "dateModified": BUILD_DATE,
        "mainEntityOfPage": SITE_URL + path,
        "author": {"@type": "Organization", "name": "Методика"},
        "publisher": {"@type": "Organization", "name": "Методика",
                      "url": SITE_URL + "/"}})

CSS = """
:root{
  --bg:#F4EDE0; --bg2:#EBE2D1; --card:#FBF7EE; --ink:#241B12; --ink2:#6F5E48;
  --line:#DED3BE; --coffee:#A9682F; --coffee-d:#854E22; --matcha:#7C8B57;
  --berry:#AE6166; --gold:#C0894A; --shadow:0 18px 50px -24px rgba(60,40,18,.45);
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);
  font-family:"Manrope",-apple-system,"Segoe UI",sans-serif;line-height:1.55;
  -webkit-font-smoothing:antialiased;overflow-x:hidden}
h1,h2,h3,.disp{font-family:"Fraunces",Georgia,serif;font-weight:600;line-height:1.04;letter-spacing:-.01em}
a{color:inherit;text-decoration:none}
img{max-width:100%}
.wrap{max-width:1180px;margin:0 auto;padding:0 24px}
.ital{font-style:italic;color:var(--coffee)}
header.site{position:sticky;top:0;z-index:50;background:rgba(244,237,224,.86);
  backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
.hd{display:flex;align-items:center;gap:24px;height:72px}
.logo{font-family:"Fraunces",serif;font-weight:600;font-size:25px;letter-spacing:-.02em;display:flex;flex-direction:column;line-height:1}
.logo small{font-family:"Manrope";font-weight:600;font-size:9.5px;letter-spacing:.26em;text-transform:uppercase;color:var(--ink2);margin-top:5px}
nav.main{display:flex;gap:18px;margin-left:10px;font-size:14px;font-weight:600}
nav.main a{color:var(--ink2);transition:color .2s;position:relative;padding:4px 0}
nav.main a:hover,nav.main a.on{color:var(--ink)}
nav.main a.on::after{content:"";position:absolute;left:0;right:0;bottom:-2px;height:2px;background:var(--coffee);border-radius:2px}
.hd .sp{flex:1}
.hd .tel{font-weight:700;font-size:15px;white-space:nowrap}
.btn{display:inline-flex;align-items:center;gap:8px;background:var(--ink);color:var(--bg);
  padding:11px 20px;border-radius:40px;font-weight:700;font-size:14px;border:1px solid var(--ink);
  transition:transform .2s,background .2s;cursor:pointer}
.btn:hover{transform:translateY(-2px);background:var(--coffee-d);border-color:var(--coffee-d)}
.btn.ghost{background:transparent;color:var(--ink)}
.btn.ghost:hover{background:var(--ink);color:var(--bg)}
.btn.sm{padding:9px 16px;font-size:13px}
.hero{padding:64px 0 30px;display:grid;grid-template-columns:1.05fr .95fr;gap:48px;align-items:center}
.badge{display:inline-flex;align-items:center;gap:8px;background:var(--card);border:1px solid var(--line);
  border-radius:40px;padding:7px 14px;font-size:13px;font-weight:600;color:var(--ink2)}
.badge b{color:var(--ink)}
.hero h1{font-size:clamp(40px,6vw,74px);margin:20px 0 0}
.hero .lead{font-size:18px;color:var(--ink2);max-width:30em;margin:20px 0 28px}
.cta-row{display:flex;gap:12px;flex-wrap:wrap}
.stars{color:var(--gold);letter-spacing:2px}
.ph{position:relative;background:radial-gradient(120% 90% at 30% 10%,#caa978 0%,#b07f4a 45%,#7c5128 100%);
   color:#fff6e9;display:flex;align-items:flex-end;overflow:hidden;box-shadow:var(--shadow)}
.ph::after{content:"";position:absolute;inset:0;background:radial-gradient(60% 40% at 80% 20%,rgba(255,255,255,.22),transparent 60%);mix-blend-mode:screen}
.ph .mono{position:absolute;top:18px;right:22px;font-family:"Fraunces",serif;font-size:30px;opacity:.5}
.ph .cap{position:relative;z-index:2;font-size:12px;letter-spacing:.16em;text-transform:uppercase;font-weight:700;opacity:.85;margin:16px}
.ph.matcha{background:radial-gradient(120% 90% at 30% 10%,#a8b481 0%,#7c8b57 45%,#566134 100%)}
.ph.berry{background:radial-gradient(120% 90% at 30% 10%,#cf9aa0 0%,#ae6166 45%,#7a3a40 100%)}
.ph.dark{background:radial-gradient(120% 90% at 30% 10%,#5a4632 0%,#37291b 60%,#241910 100%)}
.hero-art{position:relative;height:460px}
.hero-art .ph{position:absolute}
.hero-art .a{width:62%;height:100%;left:0;top:0;border-radius:200px 200px 28px 28px}
.hero-art .b{width:44%;height:58%;right:0;top:8%;border-radius:28px;background:radial-gradient(120% 90% at 30% 10%,#a8b481,#7c8b57 60%,#566134)}
.hero-art .c{width:40%;height:46%;right:6%;bottom:0;border-radius:28px;background:radial-gradient(120% 90% at 30% 10%,#cf9aa0,#ae6166 60%,#7a3a40)}
section{padding:62px 0}
.eyebrow{font-size:12px;letter-spacing:.22em;text-transform:uppercase;font-weight:700;color:var(--coffee)}
.sec-h{font-size:clamp(28px,4vw,44px);margin:8px 0 0}
.sec-sub{color:var(--ink2);font-size:17px;max-width:42em;margin:14px 0 0}
.alt{background:var(--bg2)}
.feats{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-top:34px}
.feat{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:20px}
.feat .ic{font-size:22px}
.feat h3{font-size:17px;margin:10px 0 5px}
.feat p{margin:0;color:var(--ink2);font-size:13.5px}
.cards{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-top:34px}
.card{background:var(--card);border:1px solid var(--line);border-radius:20px;overflow:hidden;display:flex;flex-direction:column;transition:transform .25s,box-shadow .25s}
.card:hover{transform:translateY(-5px);box-shadow:var(--shadow)}
.card .top{height:140px;position:relative}
.card .body{padding:16px 17px 18px}
.card .tag{font-size:11px;letter-spacing:.12em;text-transform:uppercase;font-weight:700;color:var(--coffee)}
.card h3{font-size:21px;margin:5px 0 6px}
.card .formula{font-size:12.5px;color:var(--ink2);margin-bottom:9px}
.card .row{display:flex;align-items:center;justify-content:space-between;margin-top:auto}
.card .price{font-weight:800;font-size:15px}
.card .more{font-size:13px;font-weight:700;color:var(--coffee)}
.mchips{position:sticky;top:71px;z-index:30;background:var(--bg);padding:13px 0;display:flex;gap:8px;flex-wrap:wrap;border-bottom:1px solid var(--line);margin:18px 0 6px}
.mchips a{font-size:12.5px;font-weight:600;padding:7px 13px;border-radius:30px;border:1px solid var(--line);background:var(--card);color:var(--ink2);white-space:nowrap;transition:.2s}
.mchips a:hover{color:var(--ink);border-color:var(--coffee)}
.mcat{margin-top:40px;scroll-margin-top:150px}
.mcat h3{font-size:24px;margin:0 0 4px}
.mcat .ce{color:var(--ink2);font-size:14px;margin:0 0 16px}
.mlist{display:grid;grid-template-columns:1fr 1fr;gap:2px 40px}
.mi{display:flex;gap:12px;align-items:baseline;padding:11px 0;border-bottom:1px dashed var(--line)}
.mi .n{font-weight:700}
.mi .dots{flex:1;border-bottom:1px dotted var(--line);transform:translateY(-4px)}
.mi .p{font-weight:800;white-space:nowrap}
.two{display:grid;grid-template-columns:1fr 1fr;gap:48px;align-items:center}
.prose p{font-size:16px;color:var(--ink2)}
.prose h2{font-size:30px;margin:0 0 14px}
.article{max-width:760px}
.article h2{font-size:25px;margin:30px 0 10px}
.article p{font-size:16.5px;color:#3a2e20;margin:0 0 14px}
.article a{color:var(--coffee);font-weight:600;text-decoration:underline}
.pill-list{display:flex;flex-wrap:wrap;gap:9px;margin-top:18px}
.pill{background:var(--card);border:1px solid var(--line);border-radius:30px;padding:8px 15px;font-size:13.5px;font-weight:600}
.revs{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:34px}
.rev{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:22px}
.rev .stars{font-size:14px}
.rev p{font-size:14.5px;margin:12px 0}
.rev .who{font-size:13px;color:var(--ink2);font-weight:700}
.ratingbox{display:flex;gap:28px;align-items:center;flex-wrap:wrap;background:var(--card);border:1px solid var(--line);border-radius:22px;padding:26px 30px;margin-top:30px}
.ratingbox .big{font-family:"Fraunces",serif;font-size:62px;line-height:1}
.aspect{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-top:26px}
.aspect .a{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px}
.aspect .a b{font-size:20px}
.aspect .a span{display:block;font-size:12.5px;color:var(--ink2)}
.faq{margin-top:30px;border-top:1px solid var(--line)}
.faq details{border-bottom:1px solid var(--line);padding:18px 0}
.faq summary{font-weight:700;font-size:17px;cursor:pointer;list-style:none;display:flex;justify-content:space-between;gap:20px}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:"+";color:var(--coffee);font-size:22px;line-height:1}
.faq details[open] summary::after{content:"–"}
.faq p{color:var(--ink2);margin:12px 0 0}
.cgrid{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:24px}
.cinfo .row{display:flex;gap:14px;padding:16px 0;border-bottom:1px solid var(--line)}
.cinfo .row .l{font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--ink2);width:120px;font-weight:700;padding-top:2px}
.cinfo .row .v{font-weight:700;font-size:16px}
.dhero{display:grid;grid-template-columns:1fr 1fr;gap:46px;align-items:center;padding:48px 0 20px}
.crumbs{font-size:13px;color:var(--ink2);padding-top:22px}
.crumbs a:hover{color:var(--coffee)}
.dmeta{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:18px}
.dmeta .b{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:16px 18px}
.dmeta .b h4{margin:0 0 6px;font-family:"Manrope";font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--coffee)}
.dmeta .b p{margin:0;font-size:14.5px;color:var(--ink2)}
.qbox{background:var(--ink);color:var(--bg);border-radius:22px;padding:30px 34px;margin-top:34px;font-family:"Fraunces",serif;font-size:24px;font-style:italic}
.qbox .au{font-family:"Manrope";font-style:normal;font-size:13px;opacity:.8;margin-top:12px;font-weight:600}
footer.site{background:var(--ink);color:#E8Dcc8;padding:56px 0 30px;margin-top:30px}
footer.site .top{display:grid;grid-template-columns:1.4fr 1fr 1fr;gap:30px}
footer.site .logo{color:#fff}
footer.site .logo small{color:#b59f80}
footer.site h4{font-size:12px;letter-spacing:.18em;text-transform:uppercase;color:#b59f80;margin:0 0 14px;font-family:"Manrope";font-weight:700}
footer.site a{display:block;color:#E8Dcc8;padding:5px 0;font-size:14.5px;opacity:.85}
footer.site a:hover{opacity:1;color:#fff}
footer.site .copy{border-top:1px solid #3b2c1d;margin-top:34px;padding-top:18px;font-size:12.5px;color:#9c876a}
.mbar{display:none}
@media(max-width:980px){nav.main{gap:13px;font-size:13px}}
@media(max-width:920px){
  nav.main,.hd .tel{display:none}
  .hero{grid-template-columns:1fr;gap:26px}.hero-art{height:300px}
  .two,.dhero,footer.site .top{grid-template-columns:1fr;gap:26px}
  .feats,.cards,.revs,.aspect{grid-template-columns:1fr 1fr}
  .mlist,.cgrid,.dmeta{grid-template-columns:1fr}
  .mchips{flex-wrap:nowrap;overflow-x:auto;top:0}
  .mbar{display:flex;position:fixed;bottom:0;left:0;right:0;z-index:60;background:var(--ink);padding:9px;gap:7px;justify-content:space-around}
  .mbar a{flex:1;text-align:center;color:var(--bg);font-size:11px;font-weight:700;padding:7px 2px}
  .mbar a span{display:block;font-size:17px;margin-bottom:2px}
  body{padding-bottom:62px}
}
.rise{opacity:0;transform:translateY(16px);animation:rise .7s cubic-bezier(.2,.7,.2,1) forwards}
@keyframes rise{to{opacity:1;transform:none}}
.d1{animation-delay:.05s}.d2{animation-delay:.13s}.d3{animation-delay:.21s}.d4{animation-delay:.29s}
"""

HEAD = """<!doctype html><html lang="ru"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="{ogtype}"><meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}"><meta property="og:url" content="{canon}">
<meta property="og:site_name" content="Методика — кофейня в Люблино"><meta property="og:locale" content="ru_RU">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='7' fill='%23241B12'/%3E%3Ctext x='16' y='23' font-family='Georgia,serif' font-size='20' fill='%23C0894A' text-anchor='middle'%3E&#1052;%3C/text%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400..700;1,9..144,400..600&family=Manrope:wght@400;600;700;800&display=swap" rel="stylesheet">
<style>__CSS__</style>"""


def header(root, active):
    links = "".join('<a class="lk%s" href="%s%s">%s</a>' % (" on" if active==h else "", root, h, l) for h, l in NAV)
    return ('<header class="site"><div class="wrap hd">'
            '<a class="logo" href="%s">Методика<small>%s</small></a>'
            '<nav class="main">%s</nav><div class="sp"></div>'
            '<a class="tel" href="tel:%s">%s</a>'
            '<a class="btn sm" href="%s" target="_blank" rel="noopener">Построить маршрут</a>'
            '</div></header>') % (root or "./", BRAND["tagline"], links, BRAND["phone_href"], BRAND["phone"], BRAND["route"])


def footer(root):
    navlinks = "".join('<a href="%s%s">%s</a>' % (root, h, l) for h, l in NAV)
    return ('<footer class="site"><div class="wrap"><div class="top">'
            '<div><a class="logo" href="%s">Методика<small>кофейня · Люблино</small></a>'
            '<p style="max-width:30em;margin:16px 0 0;opacity:.8">Кофейня хорошего дня на Люблинской улице рядом с ЖК «Люблинский парк». Спешелти-кофе, матча, бабл-ти, завтраки и десерты — каждый день.</p></div>'
            '<div><h4>Навигация</h4>%s</div>'
            '<div><h4>Контакты</h4><a href="%s" target="_blank" rel="noopener">%s</a><a href="tel:%s">%s</a>'
            '<a href="%s" target="_blank" rel="noopener">Яндекс.Карты →</a>'
            '<a href="https://t.me/METODIKA_LYUBLINO" target="_blank" rel="noopener">Telegram-канал →</a>'
            '<span style="display:block;color:#b59f80;font-size:13.5px;margin-top:8px">%s</span></div>'
            '</div><div class="copy">© 2026 Методика · Люблино, ЮВАО · metodika-coffee.ru</div></div></footer>') % (
        root or "./", navlinks, BRAND["route"], BRAND["addr"], BRAND["phone_href"], BRAND["phone"], BRAND["route"], BRAND["hours"])


def mbar(root):
    return ('<div class="mbar"><a href="%s" target="_blank"><span>📍</span>Маршрут</a>'
            '<a href="%smenu/"><span>☕</span>Меню</a><a href="%sdostavka/"><span>🛵</span>Доставка</a>'
            '<a href="tel:%s"><span>📞</span>Позвонить</a></div>') % (BRAND["route"], root, root, BRAND["phone_href"])


def faq_block(qa, title="Коротко о главном", alt=False):
    rows = "".join('<details%s><summary>%s</summary><p>%s</p></details>' % (" open" if i==0 else "", q, a) for i, (q, a) in enumerate(qa))
    return ('<section%s><div class="wrap" style="max-width:820px"><span class="eyebrow">Вопросы</span>'
            '<h2 class="sec-h">%s</h2><div class="faq">%s</div></div></section>') % (' class="alt"' if alt else '', title, rows)


def page(depth, slug_dir, active, title, desc, body, jsonld="", ogtype="website"):
    root = "../" * depth
    path = "/" + slug_dir + "/" if slug_dir else "/"
    canon = SITE_URL + path
    robots = "noindex,nofollow" if NOINDEX else "index,follow,max-image-preview:large"
    h = HEAD.format(title=esc(title), desc=esc(desc), robots=robots, canon=canon, ogtype=ogtype).replace("__CSS__", CSS)
    out = h + jsonld + "</head><body>" + header(root, active) + body + footer(root) + mbar(root) + "</body></html>"
    d = os.path.join(OUT, slug_dir) if slug_dir else OUT
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
        f.write(out)
    PAGES.append(path)


def ph(cls, cap, mono=False):
    m = '<span class="mono">М</span>' if mono else ''
    return '<div class="ph %s">%s<span class="cap">%s</span></div>' % (cls, m, cap)


# ---------------- ДАННЫЕ: НАПИТКИ ----------------
DRINKS = [
 dict(slug="kapuchino", name="Капучино", tag="баланс", price="250", cls="", cat="Кофе",
   formula="эспрессо · молоко · утро",
   short="Баланс эспрессо и молока. Для утра, прогулки и первого спокойного решения дня.",
   taste="Плотная бархатная пенка, мягкая горчинка эспрессо и ореховое послевкусие. Не кисло и не горько — ровно посередине, как и должно быть утром.",
   who="Тем, кто любит классику и начинает день без спешки. Понятный, тёплый первый кофе без сюрпризов.",
   pairs="Свежий круассан, чизкейк или овсяное печенье — всё, что поддерживает кофе, а не спорит с ним.",
   quote="Обожаю их капучино — нежный, пенка идеальная, никогда не горчит.", author="Полина С., Яндекс.Карты",
   seo="Капучино в кофейне «Методика» готовят на свежеобжаренном зерне прямо на Люблинской улице рядом с ЖК «Люблинский парк». Заходите за капучино с собой по пути на прогулку или перед работой рядом с Братиславской.",
   related=["latte","raf","filtr"]),
 dict(slug="latte", name="Латте", tag="мягкость", price="300", cls="", cat="Кофе",
   formula="молоко · спокойствие · прогулка",
   short="Молочный, тёплый, обволакивающий. Когда хочется кофе помягче и без резкости.",
   taste="Много молока, деликатная кофейная основа и сливочная сладость без сахара. Мягкий вкус, который не будит резко, а аккуратно настраивает.",
   who="Тем, кто любит кофе помолочнее и берёт стакан с собой на прогулку. Хорош и для тех, кто только привыкает к кофе.",
   pairs="Корица, ваниль или сезонный сироп. Латте сам по себе как маленький перекус.",
   quote="Латте здесь не водянистый, а правда сливочный. Беру с собой к парку.", author="Марк Д., Яндекс.Карты",
   seo="Латте в «Методике» — про мягкость и неспешность. Мы на Люблинской улице рядом с ЖК «Люблинский парк»: латте, капучино, раф и матча каждый день у дома в Люблино.",
   related=["kapuchino","raf","ice-latte"]),
 dict(slug="raf", name="Раф", tag="сливочный уют", price="370", cls="berry", cat="Кофе",
   formula="сливки · сладость · уют",
   short="Сливочный, мягкий, десертный. Когда хочется не просто кофе, а маленький ритуал.",
   taste="Сливки, эспрессо и нежная сладость, взбитые в плотную тёплую текстуру. Десерт, который можно пить — ванильный, обволакивающий.",
   who="Тем, кто хочет себя порадовать и любит послаще. Раф — это про паузу среди дня. Есть медовый и арахисовый.",
   pairs="Хорош сам по себе, но идеален с печеньем, тартом или кусочком шоколада.",
   quote="Раф у Методики — мой способ сделать обычный день чуть приятнее.", author="Лера, Яндекс.Карты",
   seo="Раф в «Методике» — сливочный десертный напиток для уютной паузы. Заходите за рафом на Люблинскую улицу рядом с ЖК «Люблинский парк»: тёплая кофейня у дома в Люблино, где можно остаться с ноутбуком.",
   related=["latte","kapuchino","matcha-latte"]),
 dict(slug="americano", name="Американо", tag="чистый кофе", price="220", cls="dark", cat="Кофе",
   formula="эспрессо · вода · ясность",
   short="Чёрный кофе без молока — яркий вкус эспрессо, смягчённый горячей водой.",
   taste="Насыщенный аромат и глубокий вкус с лёгкой горчинкой. Бодрит без тяжести и не перебивает десерт.",
   who="Тем, кто любит вкус кофе без молока и ценит ясную голову с утра или за работой.",
   pairs="Круассан, сырник или долька тёмного шоколада.",
   quote="Беру американо и сажусь поработать — Wi-Fi летает, розетки есть.", author="Гибискус, Яндекс.Карты",
   seo="Американо в кофейне «Методика» — для тех, кто любит чистый вкус кофе. Рядом с ЖК «Люблинский парк» и метро Братиславская: удобно зайти за кофе с собой или поработать с ноутбуком.",
   related=["filtr","kapuchino","flat-white"]),
 dict(slug="flat-white", name="Флэт уайт", tag="плотный и сливочный", price="270", cls="", cat="Кофе",
   formula="двойной эспрессо · микропенка",
   short="Густой и насыщенный, с тонкой бархатной микропенкой. Баланс силы эспрессо и нежности молока.",
   taste="Больше кофе, чем в латте, и тоньше пенка, чем в капучино. Сливочный, но с характером — вкус зерна слышно.",
   who="Тем, кто хочет молочный кофе, но с выраженным кофейным вкусом. Для ценителей баланса.",
   pairs="Трубочка со сгущёнкой, бельгийские вафли или сырник.",
   quote="Флэт уайт здесь идеальный — плотный, без водянистости.", author="гость «Методики»",
   seo="Флэт уайт в «Методике» на Люблинской улице рядом с ЖК «Люблинский парк» — насыщенный молочный кофе на свежем зерне. Кофейня у дома в Люблино, кофе с собой и на месте.",
   related=["kapuchino","latte","americano"]),
 dict(slug="filtr", name="Фильтр-кофе", tag="каждый день новое зерно", price="220", cls="dark", cat="Кофе",
   formula="зерно дня · воронка · чистота",
   short="Каждое утро завариваем фильтр на новом зерне из разных стран. Сегодня Эфиопия с ягодными нотами, завтра Кения.",
   taste="Чистый, прозрачный вкус без горечи — раскрывает характер конкретного зерна: ягодные, цитрусовые или цветочные ноты.",
   who="Тем, кто любит кофе как чай — распробовать терруар, без молока и сахара. Наша главная гордость.",
   pairs="Лёгкий десерт или ничего — хороший фильтр самодостаточен.",
   quote="Сегодня эфиопия с ягодными нотами, завтра Кения — и всегда идеально, без горечи.", author="Гибискус, Яндекс.Карты",
   seo="Фильтр-кофе — визитка «Методики». Каждый день варим спешелти-фильтр на разном зерне рядом с ЖК «Люблинский парк». Лучший фильтр-кофе в Люблино, по отзывам гостей у Братиславской.",
   related=["americano","kapuchino","raf"]),
 dict(slug="matcha-latte", name="Матча-латте", tag="церемониальная матча", price="360", cls="matcha", cat="Матча",
   formula="матча · молоко · мягкая энергия",
   short="Премиальная матча без горечи на молоке или растительном. Бодрит иначе, чем кофе — мягко и ровно.",
   taste="Травянисто-сливочный вкус, без терпкой горечи дешёвой матчи. Есть айс-версия и авторские: манго-кокос, банан-шоколад, черничная лагуна.",
   who="Тем, кто хочет энергию без кофе, и любителям матчи, которые ценят качество порошка.",
   pairs="Сырники, ПП-десерты или тарталетка с голубикой.",
   quote="Подсели на их матча-меню — манго-кокос и банан-шоколад просто невероятные.", author="Катарина Е., Яндекс.Карты",
   seo="Матча-латте в «Методике» — на церемониальной матче премиального качества. Лучшая матча в Люблино рядом с ЖК «Люблинский парк»: классическая, айс и авторские сочетания.",
   related=["bubble-tea","raf","ice-latte"]),
 dict(slug="bumble", name="Бамбл", tag="эспрессо + сок + лёд", price="360", cls="berry", cat="Холодные",
   formula="сок · эспрессо · лёд",
   short="Слоёный холодный кофе: эспрессо на свежем соке со льдом. На апельсиновом, гранатовом, грейпфрутовом, персиковом или вишнёвом.",
   taste="Яркий контраст: фруктовая кислинка снизу и кофейная горчинка сверху. Освежает в жару и смотрится эффектно.",
   who="Тем, кто хочет необычный холодный кофе и любит фруктовые сочетания.",
   pairs="Лёгкий перекус, сэндвич или круассан с красной рыбой.",
   quote="Самый вкусный бамбл делают! И все другие напитки тоже.", author="Лили, Яндекс.Карты",
   seo="Бамбл в «Методике» — модный холодный кофе на свежем соке рядом с ЖК «Люблинский парк». Освежающий кофе с собой в Люблино: пять вкусов сока на выбор.",
   related=["ice-latte","matcha-latte","bubble-tea"]),
 dict(slug="ice-latte", name="Айс-латте", tag="холодная классика", price="310", cls="", cat="Холодные",
   formula="эспрессо · молоко · лёд",
   short="Прохлада летнего дня: насыщенный эспрессо и нежное молоко со льдом.",
   taste="Освежающий, мягкий, не разбавленный. Кофе чувствуется даже сквозь лёд.",
   who="Тем, кто берёт кофе на прогулку к парку в жару и не любит горячее летом.",
   pairs="Бельгийские вафли, чизкейк или просто хорошая погода.",
   quote="Беру айс-латте с собой к Люблинскому парку — то, что нужно летом.", author="гость «Методики»",
   seo="Айс-латте в «Методике» — холодная кофейная классика рядом с ЖК «Люблинский парк». Кофе с собой в Люблино у метро Братиславская каждый день.",
   related=["bumble","latte","matcha-latte"]),
 dict(slug="bubble-tea", name="Бабл-ти", tag="с джус-боллами", price="470", cls="berry", cat="Бабл-ти",
   formula="чай/матча · молоко · тапиока",
   short="Молочный или фруктовый, с лопающимися джус-боллами или тапиокой. Клубничное облако, матча весенний сад.",
   taste="Сладкий, текстурный, с игрой вкусов: сырная пенка, ягодные боллы, мягкая основа. Любимец детей и взрослых.",
   who="Тем, кто хочет напиток-развлечение, и компаниям — отлично заходит под настолки.",
   pairs="Маффин, макаронс или вафли. Хорош сам по себе.",
   quote="Бабл-ти с джусболлами очень освежает в жару.", author="Елизавета М., Яндекс.Карты",
   seo="Бабл-ти в «Методике» рядом с ЖК «Люблинский парк»: молочный и фруктовый, с тапиокой и джус-боллами. Где попить бабл-ти в Люблино — у дома, каждый день.",
   related=["matcha-latte","bumble","ice-latte"]),
]
DMAP = {d["slug"]: d for d in DRINKS}


def drink_card(d, root):
    inner = '<div class="ph %s" style="position:absolute;inset:0">%s<span class="cap">фото · %s</span></div>' % (
        d["cls"], '<span class="mono">М</span>', d["name"])
    return ('<a class="card" href="%snapitki/%s/"><div class="top">%s</div>'
            '<div class="body"><span class="tag">%s</span><h3>%s</h3>'
            '<div class="formula">%s</div><div class="row"><span class="price">от %s ₽</span>'
            '<span class="more">Подробнее →</span></div></div></a>') % (
        root, d["slug"], inner, d["tag"], d["name"], d["formula"], d["price"])


def build_drink(d):
    root = "../../"
    rel = "".join(drink_card(DMAP[s], root) for s in d["related"] if s in DMAP)
    art = ('<div class="ph %s" style="height:420px;border-radius:200px 200px 30px 30px">'
           '<span class="mono">М</span><span class="cap">фото · %s</span></div>') % (d["cls"], d["name"])
    qa = [
        ("Сколько стоит %s в «Методике»?" % d["name"], "Цена — от %s ₽. Актуальное меню и цены смотрите на странице меню." % d["price"]),
        ("Где попробовать %s в Люблино?" % d["name"], "В кофейне «Методика»: %s, рядом с ЖК «Люблинский парк», ежедневно 8:00–22:00." % BRAND["addr"]),
        ("Можно взять %s с собой или заказать доставку?" % d["name"], "Да, делаем кофе с собой, а доставка по Люблино работает через Яндекс.Еду."),
    ]
    body = (
      '<div class="wrap"><div class="crumbs"><a href="%s">Главная</a> / <a href="%smenu/">Меню</a> / <a href="%snapitki/">Напитки</a> / %s</div></div>'
      '<div class="wrap"><div class="dhero"><div><span class="eyebrow">%s</span>'
      '<h1 style="font-size:clamp(34px,5vw,58px);margin:10px 0 0">%s<br><span class="ital">в Люблино</span></h1>'
      '<div class="formula" style="font-size:15px;margin:16px 0 0;color:var(--ink2)">%s</div>'
      '<p class="lead" style="margin:14px 0 22px">%s</p>'
      '<div style="font-size:22px;font-weight:800;margin-bottom:18px">от %s ₽</div>'
      '<div class="cta-row"><a class="btn" href="%s" target="_blank" rel="noopener">Построить маршрут</a>'
      '<a class="btn ghost" href="%sdostavka/">Заказать доставку</a></div></div>%s</div>'
      '<div class="dmeta"><div class="b"><h4>Какой на вкус</h4><p>%s</p></div>'
      '<div class="b"><h4>Кому подойдёт</h4><p>%s</p></div>'
      '<div class="b"><h4>С чем попробовать</h4><p>%s</p></div>'
      '<div class="b"><h4>Где выпить</h4><p>%s · %s. %s</p></div></div>'
      '<div class="qbox">«%s»<div class="au">%s</div></div>'
      '<section style="padding:46px 0 10px"><p class="prose" style="max-width:50em;color:var(--ink2)">%s</p></section></div>'
      '%s'
      '<section class="alt"><div class="wrap"><span class="eyebrow">Попробуйте ещё</span>'
      '<h2 class="sec-h">Похожие напитки</h2><div class="cards" style="grid-template-columns:repeat(3,1fr)">%s</div></div></section>'
    ) % (root, root, root, d["name"], d["tag"], d["name"], d["formula"], d["short"], d["price"],
         BRAND["route"], root, art, d["taste"], d["who"], d["pairs"], BRAND["addr"], BRAND["metro"], BRAND["hours"],
         d["quote"], d["author"], d["seo"],
         faq_block(qa, "Частые вопросы о напитке"), rel)
    jsonld = (ld_menuitem(d) + ld_faq(qa) + ld_breadcrumb(
        [("Главная","/"),("Меню","/menu/"),("Напитки","/napitki/"),(d["name"], "/napitki/%s/" % d["slug"])]))
    page(2, "napitki/"+d["slug"], "napitki/",
         "%s в Люблино — цена и где попробовать | кофейня «Методика»" % d["name"], d["short"],
         body, jsonld, ogtype="product")


# ---------------- ГЛАВНАЯ ----------------
def build_home():
    root = ""
    feats = [("☕","Фильтр на ротации зерна","Каждый день новое зерно из разных стран — Эфиопия, Кения. Чистый вкус без горечи."),
        ("🐾","Pet-friendly","Для собак — вода и угощения. Заходите с питомцем по пути на прогулку."),
        ("🧸","Детский уголок","Маленькая игровая зона — удобно зайти семьёй с детьми."),
        ("🎲","Настолки и Wi-Fi","Большой выбор игр, розетки и быстрый интернет — можно работать и зависать.")]
    fhtml = "".join('<div class="feat rise d%d"><div class="ic">%s</div><h3>%s</h3><p>%s</p></div>' % (i+1,ic,t,p) for i,(ic,t,p) in enumerate(feats))
    cards = "".join(drink_card(d, root) for d in DRINKS[:8])
    revs = [("В МЕТОДИКЕ настоящий культ кофе. Каждый день варят фильтр на разном зерне — такой вкусный фильтр первый раз пробую.","Саша Щ., Кофеман"),
        ("Обожаю их капучино — нежный, пенка идеальная, никогда не горчит. Вечером беру декаф.","Полина С."),
        ("Огромный выбор настольных игр, подсели на матча-меню, а бабл-ти с кофе — прикольная штука.","Катарина Е.")]
    rhtml = "".join('<div class="rev"><div class="stars">★★★★★</div><p>«%s»</p><div class="who">%s · Яндекс.Карты</div></div>' % (t,w) for t,w in revs)
    qa = [("Где находится кофейня «Методика»?","Люблинская ул., 76, корп. 2 (секция 3), рядом с ЖК «Люблинский парк», в нескольких минутах от метро Братиславская."),
        ("Можно прийти с собакой?","Да, мы pet-friendly. Для собак всегда есть вода и угощения."),
        ("Можно поработать с ноутбуком?","Конечно: розетки, быстрый Wi-Fi, удобные кресла и тихая атмосфера."),
        ("Есть доставка?","Да, доставка по Люблино оформляется через Яндекс.Еду — кофе, завтраки и десерты."),
        ("Чем вы отличаетесь от соседних кофеен?","Спешелти-кофе и фильтр на ротации зерна каждый день, церемониальная матча, авторские напитки и рейтинг 5,0 на Яндекс.Картах.")]
    fqhtml = "".join('<details%s><summary>%s</summary><p>%s</p></details>' % (" open" if i==0 else "",q,a) for i,(q,a) in enumerate(qa))
    body = (
      '<div class="wrap"><div class="hero"><div>'
      '<span class="badge rise"><span class="stars">★★★★★</span> <b>%s</b> · %s отзывов · «Хорошее место 2026»</span>'
      '<h1 class="rise d1">Методика <span class="ital">хорошего кофе</span> в Люблино</h1>'
      '<p class="lead rise d2">Уютная кофейня на Люблинской улице рядом с ЖК «Люблинский парк». Спешелти-кофе, матча, бабл-ти, завтраки и десерты — каждый день, у вашего дома.</p>'
      '<div class="cta-row rise d3"><a class="btn" href="%s" target="_blank" rel="noopener">Построить маршрут</a>'
      '<a class="btn ghost" href="menu/">Посмотреть меню</a></div></div>'
      '<div class="hero-art rise d2"><div class="ph a"><span class="mono">М</span><span class="cap">фото · кофе с собой</span></div>'
      '<div class="ph b"><span class="cap">матча</span></div><div class="ph c"><span class="cap">десерт</span></div></div></div></div>'
      '<section style="padding-top:18px"><div class="wrap"><span class="eyebrow">Почему сюда возвращаются</span>'
      '<h2 class="sec-h">Не просто рядом — по-настоящему своё место</h2><div class="feats">%s</div></div></section>'
      '<section class="alt"><div class="wrap"><span class="eyebrow">Витрина настроений</span>'
      '<h2 class="sec-h">Напитки, ради которых выходят из дома</h2>'
      '<p class="sec-sub">У каждого напитка — своя формула вкуса. Нажмите, чтобы узнать подробнее.</p>'
      '<div class="cards">%s</div><div style="margin-top:24px"><a class="btn ghost" href="napitki/">Все напитки →</a> <a class="btn ghost" href="menu/">Полное меню →</a></div></div></section>'
      '<section><div class="wrap two"><div><span class="eyebrow">Атмосфера</span>'
      '<h2 class="sec-h" style="margin-bottom:14px">Тёплый свет, живые детали, ваш ритм</h2>'
      '<p class="prose">Спешелти-кофе на свежем зерне, церемониальная матча и бабл-ти с тапиокой. Можно остаться с ноутбуком, прийти с ребёнком или зайти с питомцем по дороге на прогулку к парку.</p>'
      '<div class="pill-list"><span class="pill">кофе с собой</span><span class="pill">можно с ноутбуком</span><span class="pill">pet-friendly</span><span class="pill">детский уголок</span><span class="pill">настольные игры</span><span class="pill">вода с цитрусом</span></div></div>'
      '<div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;height:380px">%s%s%s%s</div></div></section>'
      '<section class="alt"><div class="wrap"><span class="eyebrow">Что говорят соседи</span>'
      '<h2 class="sec-h">Рейтинг 5,0 — и за дело</h2><div class="revs">%s</div>'
      '<div style="margin-top:22px"><a class="btn ghost" href="otzyvy/">Все отзывы →</a></div></div></section>'
      '<section><div class="wrap two"><div><span class="eyebrow">Как добраться</span>'
      '<h2 class="sec-h" style="margin-bottom:14px">Ваш кофейный маршрут на Люблинской</h2>'
      '<div class="cinfo"><div class="row"><div class="l">Адрес</div><div class="v">Люблинская ул., 76, к.2</div></div>'
      '<div class="row"><div class="l">Метро</div><div class="v">Братиславская</div></div>'
      '<div class="row"><div class="l">Часы</div><div class="v">Ежедневно 8:00–22:00</div></div>'
      '<div class="row"><div class="l">Телефон</div><div class="v">%s</div></div></div>'
      '<div class="cta-row" style="margin-top:18px"><a class="btn" href="%s" target="_blank" rel="noopener">Построить маршрут</a><a class="btn ghost" href="dostavka/">Доставка</a></div></div>'
      '<div class="ph dark" style="height:360px;border-radius:24px"><span class="cap">карта · Люблинская, 76к2</span></div></div></section>'
      '<section class="alt"><div class="wrap" style="max-width:820px"><span class="eyebrow">Вопросы</span>'
      '<h2 class="sec-h">Коротко о главном</h2><div class="faq">%s</div></div></section>'
      '<section><div class="wrap" style="max-width:860px"><h2 style="font-size:24px">Кофейня в Люблино рядом с ЖК «Люблинский парк»</h2>'
      '<p class="prose">«Методика» — это кофейня на Люблинской улице рядом с ЖК «Люблинский парк» в районе Люблино, ЮВАО. К нам удобно зайти за кофе с собой по пути на прогулку, перед работой или после встречи рядом с Братиславской. В меню — капучино, латте, раф, фильтр-кофе на ротации зерна, матча, бабл-ти, айс-латте, десерты и лёгкие завтраки.</p>'
      '<p class="prose">Если ищете, где выпить кофе в Люблино или кофейню у дома рядом с Братиславской, «Методика» рядом каждый день. Готовим напитки на свежем зерне, делаем церемониальную матчу и бабл-ти с тапиокой, а кофе с собой собираем быстро. Можно остаться с ноутбуком, прийти с ребёнком или зайти с питомцем.</p></div></section>'
    ) % (BRAND["rating"], BRAND["reviews"], BRAND["route"], fhtml, cards,
         ph("","фото · фасад"), ph("matcha","фото · бариста"), ph("berry","фото · десерты"), ph("dark","фото · столик у окна"),
         rhtml, BRAND["phone"], BRAND["route"], fqhtml)
    jsonld = ld_localbusiness() + ld_faq(qa) + ld_breadcrumb([("Главная","/")])
    page(0, "", "", "Методика — кофейня в Люблино рядом с ЖК «Люблинский парк»",
         "Уютная кофейня на Люблинской улице рядом с ЖК «Люблинский парк». Спешелти-кофе, фильтр на ротации зерна, матча, бабл-ти, завтраки. Рейтинг 5,0, кофе с собой и доставка.", body, jsonld)


# ---------------- МЕНЮ ----------------
MENU = [
 ("Кофе классика","свежее зерно, эспрессо-база",[("Капучино","250 ₽"),("Флэт уайт","270 ₽"),("Американо","220 ₽"),("Латте","300 ₽"),("Раф","370 ₽"),("Фильтр-кофе","220 ₽")]),
 ("Авторские напитки","фирменные сочетания",[("Огненный тропик","420 ₽"),("Латте Малина в шоколаде","370 ₽"),("Латте Шоколадная халва","390 ₽"),("Латте Синнабон","380 ₽"),("Сырный латте","380 ₽"),("Раф Медовый / Арахисовый","380 ₽")]),
 ("Холодные","айс, тоники, бамблы",[("Бамбл (5 вкусов сока)","360 ₽"),("Эспрессо-тоник","300 ₽"),("Айс-латте","310 ₽"),("Фраппучино карамель/клубника","440 ₽")]),
 ("Матча","церемониальная, без горечи",[("Айс матча-латте","360 ₽"),("Матча манго-кокос","450 ₽"),("Матча банан-шоколад","450 ₽"),("Матча Черничная лагуна","440 ₽"),("Матча-тоник с манго","410 ₽")]),
 ("Бабл-ти","с джус-боллами и тапиокой",[("Клубничное облако","470 ₽"),("Матча весенний сад","470 ₽")]),
 ("Какао и горячий шоколад","",[("Какао","290 ₽"),("Малиновый какао","400 ₽"),("Горячий шоколад","250 ₽"),("Горячий шоколад Спешел","300 ₽")]),
 ("Чай и лимонады","",[("Чай в чайнике","270 ₽"),("Облепиховый / Ягодный","390 ₽"),("Пунш Манго-Облепиха","420 ₽"),("Мохито","370 ₽")]),
 ("Завтраки","готовим прямо в кофейне",[("Каша 5 злаков","160 ₽"),("Каша ягодная","210 ₽"),("Сырники","240 ₽"),("Блины с ветчиной и сыром","390 ₽")]),
 ("Вафли бельгийские","",[("Малиновый рай","450 ₽"),("Воздушный банан","450 ₽"),("Ореховая фантазия","450 ₽")]),
 ("Сэндвичи и пицца","",[("Сэндвич в ассортименте","370 ₽"),("Гриль-чиз Цезарь / Тунец","480 ₽"),("Круассан с красной рыбой","440 ₽"),("Ролл Цезарь / фирменный","370 ₽"),("Римская пицца (6 видов)","700 ₽")]),
 ("Десерты","витрина обновляется",[("Кейкпопс","270 ₽"),("Трубочка со сгущёнкой","220 ₽"),("Тарталетка с голубикой","410 ₽"),("Черничный торт","390 ₽"),("Макаронс (11 видов)","140 ₽"),("Торты на заказ","по запросу")]),
 ("Зерно навынос","помол в подарок",[("Q Profit — Бразилия + Эфиопия","1100 ₽ / 200 г")]),
]

def build_menu():
    cats = ""
    chips = ""
    sections = []
    for i, (title, ce, items) in enumerate(MENU):
        cid = "cat%d" % i
        chips += '<a href="#%s">%s</a>' % (cid, title)
        rows = "".join('<div class="mi"><span class="n">%s</span><span class="dots"></span><span class="p">%s</span></div>' % (n,p) for n,p in items)
        cats += '<div class="mcat" id="%s"><h3>%s</h3>%s<div class="mlist">%s</div></div>' % (
            cid, title, ('<p class="ce">%s</p>' % ce) if ce else '<div style="height:8px"></div>', rows)
        mitems = []
        for n,p in items:
            mi = {"@type":"MenuItem","name":n}
            pn = price_num(p)
            if pn: mi["offers"]={"@type":"Offer","price":pn,"priceCurrency":"RUB"}
            mitems.append(mi)
        sections.append({"@type":"MenuSection","name":title,"hasMenuItem":mitems})
    qa = [("Сколько стоит кофе в «Методике»?","Капучино — 250 ₽, латте — 300 ₽, раф — 370 ₽, фильтр-кофе — 220 ₽. Полное меню с ценами — на этой странице."),
        ("Есть ли веганские и растительные опции?","Да, многие напитки готовим на растительном молоке, есть веган-сэндвичи и ПП-десерты."),
        ("Можно заказать торт на заказ?","Да, делаем торты на заказ (например, «Молочная девочка») — уточните детали по телефону.")]
    body = ('<div class="wrap"><div class="crumbs" style="padding-top:22px"><a href="../">Главная</a> / Меню</div>'
      '<section style="padding:30px 0 10px"><span class="eyebrow">Меню и цены</span>'
      '<h1 class="sec-h" style="font-size:clamp(32px,5vw,52px)">Меню кофейни «Методика» в Люблино</h1>'
      '<p class="sec-sub">Спешелти-кофе на свежем зерне, матча, бабл-ти, завтраки и десерты. Цены актуальны, витрина десертов обновляется. Люблинская, 76к2 рядом с ЖК «Люблинский парк».</p>'
      '<div class="cta-row" style="margin-top:20px"><a class="btn" href="../dostavka/">Заказать доставку</a><a class="btn ghost" href="%s" target="_blank" rel="noopener">Построить маршрут</a></div>'
      '<div class="mchips">%s</div>'
      '%s<div style="height:30px"></div></section></div>%s') % (BRAND["route"], chips, cats, faq_block(qa, "Частые вопросы о меню", alt=True))
    menu_ld = ld({"@context":"https://schema.org","@type":"Menu","name":"Меню кофейни Методика","hasMenuSection":sections})
    jsonld = menu_ld + ld_faq(qa) + ld_breadcrumb([("Главная","/"),("Меню","/menu/")])
    page(1, "menu", "menu/", "Меню и цены — кофейня «Методика» в Люблино",
         "Полное меню кофейни «Методика» с ценами: кофе, матча, бабл-ти, завтраки, десерты, пицца. Люблинская, 76к2 рядом с ЖК «Люблинский парк».", body, jsonld)


def build_napitki():
    cards = "".join(drink_card(d, "../") for d in DRINKS)
    body = ('<div class="wrap"><div class="crumbs" style="padding-top:22px"><a href="../">Главная</a> / Напитки</div>'
      '<section style="padding:30px 0 10px"><span class="eyebrow">Напитки</span>'
      '<h1 class="sec-h" style="font-size:clamp(32px,5vw,52px)">Кофе и авторские напитки в Люблино</h1>'
      '<p class="sec-sub">От классического капучино до фильтра на ротации зерна, церемониальной матчи и бабл-ти. Выберите напиток — расскажем про вкус, кому подойдёт и с чем попробовать.</p>'
      '<div class="cards">%s</div><div style="height:30px"></div></section></div>') % cards
    jsonld = ld_breadcrumb([("Главная","/"),("Напитки","/napitki/")])
    page(1, "napitki", "napitki/", "Напитки — кофе, матча, бабл-ти в Люблино | Методика",
         "Кофе, матча, бабл-ти и авторские напитки в кофейне «Методика» рядом с ЖК «Люблинский парк». Капучино, раф, фильтр, бамбл, айс-латте.", body, jsonld)


def build_zavtraki():
    qa = [("Во сколько начинаются завтраки?","Завтраки доступны с открытия — ежедневно с 8:00. Каши и сырники готовим прямо в кофейне."),
        ("Есть ли ПП-завтраки?","Да, есть каши на воде/растительном молоке и лёгкие ПП-десерты."),
        ("Где позавтракать рядом с метро Братиславская?","В «Методике» на Люблинской, 76к2 рядом с ЖК «Люблинский парк» — несколько минут от Братиславской.")]
    body = ('<div class="wrap"><div class="crumbs" style="padding-top:22px"><a href="../">Главная</a> / Завтраки</div>'
      '<section style="padding:30px 0 0"><div class="two"><div>'
      '<span class="eyebrow">Завтраки</span><h1 class="sec-h" style="font-size:clamp(30px,5vw,50px);margin-bottom:14px">Где позавтракать в Люблино</h1>'
      '<p class="prose">Каши варим прямо в кофейне, сырники подаём со сгущёнкой, манго или ягодным топпингом. Добавьте к завтраку <a href="../napitki/kapuchino/">капучино</a>, <a href="../napitki/raf/">раф</a> или <a href="../napitki/filtr/">фильтр</a> на зерне дня — и спокойное утро рядом с ЖК «Люблинский парк» обеспечено.</p>'
      '<div class="cta-row" style="margin-top:18px"><a class="btn" href="%s" target="_blank" rel="noopener">Как добраться</a><a class="btn ghost" href="../dostavka/">Доставка завтрака</a></div></div>'
      '<div class="ph" style="height:340px;border-radius:24px"><span class="cap">фото · сырники и кофе</span></div></div></section>'
      '<section style="padding-top:0"><div class="wrap" style="padding:0"><div class="mcat"><h3>Меню завтраков</h3><div class="mlist">'
      '<div class="mi"><span class="n">Каша 5 злаков</span><span class="dots"></span><span class="p">160 ₽</span></div>'
      '<div class="mi"><span class="n">Каша 5 злаков ягодная</span><span class="dots"></span><span class="p">210 ₽</span></div>'
      '<div class="mi"><span class="n">Сырники (сгущёнка / манго / ягоды)</span><span class="dots"></span><span class="p">240 ₽</span></div>'
      '<div class="mi"><span class="n">Блины с ветчиной и сыром</span><span class="dots"></span><span class="p">390 ₽</span></div>'
      '<div class="mi"><span class="n">Вафли бельгийские (3 вида)</span><span class="dots"></span><span class="p">450 ₽</span></div>'
      '<div class="mi"><span class="n">Сэндвичи и круассаны</span><span class="dots"></span><span class="p">от 370 ₽</span></div>'
      '</div></div></div></section>%s') % (BRAND["route"], faq_block(qa, "Частые вопросы о завтраках", alt=True))
    jsonld = ld_faq(qa) + ld_breadcrumb([("Главная","/"),("Завтраки","/zavtraki/")])
    page(1, "zavtraki", "zavtraki/", "Завтраки в Люблино — где позавтракать | кофейня «Методика»",
         "Завтраки в кофейне «Методика» рядом с ЖК «Люблинский парк»: каши, сырники, блины, вафли и сэндвичи. Где позавтракать в Люблино у Братиславской.", body, jsonld)


def build_dostavka():
    steps = [("1","Выберите «Методику»","Найдите кофейню «Методика» в приложении Яндекс.Еда — мы доставляем по Люблино и району Братиславской."),
             ("2","Соберите заказ","Кофе, авторские напитки, завтраки и десерты — всё из нашего меню."),
             ("3","Получите быстро","Привезём тёплым и аккуратно упакованным. Кофе с собой — без потери темпа утра.")]
    sh = "".join('<div class="feat"><div class="ic" style="font-family:Fraunces;font-size:26px;color:var(--coffee)">%s</div><h3>%s</h3><p>%s</p></div>' % (n,t,p) for n,t,p in steps)
    qa = [("Как заказать доставку из «Методики»?","Через приложение Яндекс.Еда: найдите кофейню «Методика» и соберите заказ из меню."),
        ("В какие районы доставляете?","По Люблино и району метро Братиславская. Точную зону смотрите в приложении."),
        ("В какие часы работает доставка?","В часы кофейни — ежедневно с 8:00 до 22:00.")]
    body = ('<div class="wrap"><div class="crumbs" style="padding-top:22px"><a href="../">Главная</a> / Доставка</div>'
      '<section style="padding:30px 0 0"><span class="eyebrow">Доставка</span>'
      '<h1 class="sec-h" style="font-size:clamp(30px,5vw,50px)">Доставка кофе и завтраков в Люблино</h1>'
      '<p class="sec-sub">Не успеваете зайти? Привезём кофе, завтраки и десерты «Методики» к вам — через Яндекс.Еду, по Люблино и району Братиславской.</p>'
      '<div class="cta-row" style="margin-top:20px"><a class="btn" href="%s" target="_blank" rel="noopener">Заказать в Яндекс.Еде</a><a class="btn ghost" href="../menu/">Посмотреть меню</a></div>'
      '<div class="feats" style="grid-template-columns:repeat(3,1fr)">%s</div>'
      '<p class="prose" style="max-width:50em;margin-top:30px">Доставка работает в часы кофейни — ежедневно с 8:00 до 22:00. Минимальный заказ и зону доставки уточняйте в приложении Яндекс.Еда. Кофейня находится на Люблинской улице, 76к2 рядом с ЖК «Люблинский парк».</p>'
      '<div style="height:10px"></div></section></div>%s') % (BRAND["route"], sh, faq_block(qa, "Частые вопросы о доставке", alt=True))
    jsonld = ld_faq(qa) + ld_breadcrumb([("Главная","/"),("Доставка","/dostavka/")])
    page(1, "dostavka", "dostavka/", "Доставка кофе и завтраков в Люблино — «Методика» (Яндекс.Еда)",
         "Доставка кофе, завтраков и десертов из кофейни «Методика» по Люблино через Яндекс.Еду. Рядом с ЖК «Люблинский парк», ежедневно 8:00–22:00.", body, jsonld)


def build_about():
    qa = [("Что такое спешелти-кофе?","Это кофе высокого класса из конкретного хозяйства, обжаренный под раскрытие вкуса. Мы варим спешелти и каждый день меняем зерно для фильтра."),
        ("Можно прийти с детьми и собакой?","Да: есть детский уголок, а для собак — вода и угощения. Мы pet-friendly и family-friendly."),
        ("Есть ли Wi-Fi и розетки для работы?","Да, быстрый Wi-Fi, розетки и удобные кресла — можно спокойно работать с ноутбуком.")]
    body = ('<div class="wrap"><div class="crumbs" style="padding-top:22px"><a href="../">Главная</a> / О кофейне</div>'
      '<section style="padding:30px 0 0"><div class="two"><div>'
      '<span class="eyebrow">О кофейне</span><h1 class="sec-h" style="font-size:clamp(30px,5vw,52px);margin-bottom:14px">Спешелти-кофе у дома в Люблино</h1>'
      '<p class="prose">«Методика» — это про методику вкуса. Мы варим спешелти-кофе на свежеобжаренном зерне и каждый день меняем зерно для фильтра: сегодня Эфиопия с ягодными нотами, завтра Кения. Бариста пробуют каждую партию, чтобы в чашке всегда был баланс — без горечи и случайностей.</p>'
      '<p class="prose">Это тёплое «третье место» рядом с ЖК «Люблинский парк»: сюда удобно зайти утром за кофе с собой, остаться с ноутбуком, прийти с ребёнком или заглянуть с собакой по пути на прогулку.</p>'
      '<div class="pill-list"><span class="pill">спешелти-кофе</span><span class="pill">фильтр на ротации зерна</span><span class="pill">церемониальная матча</span><span class="pill">pet-friendly</span><span class="pill">детский уголок</span><span class="pill">настольные игры</span><span class="pill">Wi-Fi и розетки</span><span class="pill">лояльность UDS</span></div></div>'
      '<div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;height:420px">%s%s%s%s</div></div></section>'
      '<section class="alt"><div class="wrap"><span class="eyebrow">Чем мы гордимся</span><h2 class="sec-h">Методика вкуса — в деталях</h2>'
      '<div class="feats"><div class="feat"><div class="ic">🫘</div><h3>Зерно от обжарщика</h3><p>Работаем со спешелти-зерном, проверяем каждую партию на дегустации.</p></div>'
      '<div class="feat"><div class="ic">🍵</div><h3>Матча премиум</h3><p>Церемониальная матча без горечи — классическая, айс и авторские сочетания.</p></div>'
      '<div class="feat"><div class="ic">⭐</div><h3>Рейтинг 5,0</h3><p>«Хорошее место 2026» и 125 отзывов на Яндекс.Картах — почти все о кофе и людях.</p></div>'
      '<div class="feat"><div class="ic">💧</div><h3>Забота о госте</h3><p>Бесплатная вода с цитрусом, угощения для собак, тёплое отношение к каждому.</p></div></div></div></section>%s') % (
        ph("dark","фото · фасад"), ph("","фото · бар"), ph("matcha","фото · матча"), ph("berry","фото · десерты"),
        faq_block(qa, "Частые вопросы о кофейне"))
    jsonld = ld_faq(qa) + ld_breadcrumb([("Главная","/"),("О кофейне","/about/")])
    page(1, "about", "about/", "О кофейне «Методика» — спешелти-кофе в Люблино",
         "Кофейня «Методика» рядом с ЖК «Люблинский парк»: спешелти-кофе, фильтр на ротации зерна, матча, pet-friendly, детский уголок, настолки. Рейтинг 5,0.", body, jsonld)


def build_otzyvy():
    asp = [("100%","Кофе"),("99%","Напитки"),("100%","Персонал"),("100%","Атмосфера")]
    ah = "".join('<div class="a"><b>%s</b><span>%s</span></div>' % (v,n) for v,n in asp)
    revs = [("Перерыл все кофейни в округе, но для работы лучше этого места не нашёл. Тихо, розетки есть, вайфай летает. А главное — фильтр-кофе каждый день на разном зерне.","Гибискус"),
        ("В МЕТОДИКЕ настоящий культ кофе. Каждый день варят фильтр на разном зерне — объездила пол-Москвы, но такой вкусный фильтр первый раз пробую.","Саша Щелкунова"),
        ("Обожаю их капучино — нежный, пенка идеальная, никогда не горчит. Вечером беру декаф, к нему трубочку со сгущёнкой.","Полина Сергиенко"),
        ("Теперь все наши посиделки с друзьями — только здесь. Огромный выбор настольных игр, подсели на матча-меню, бабл-ти с кофе — прикольная штука.","Катарина Ерохина"),
        ("Очень любят собачек, всегда есть для них бесплатная вода и угощения. Сутра проснулся, гуляю с собакой — сразу к ним.","Владимир Рожков"),
        ("Великолепная атмосфера и вкуснейший кофе. Встречают с улыбкой, дополнительный заряд хорошего настроения на день.","Алёна Городовиченко")]
    rh = "".join('<div class="rev"><div class="stars">★★★★★</div><p>«%s»</p><div class="who">%s · Яндекс.Карты</div></div>' % (t,w) for t,w in revs)
    body = ('<div class="wrap"><div class="crumbs" style="padding-top:22px"><a href="../">Главная</a> / Отзывы</div>'
      '<section style="padding:30px 0 0"><span class="eyebrow">Отзывы</span>'
      '<h1 class="sec-h" style="font-size:clamp(30px,5vw,50px)">Отзывы о кофейне «Методика»</h1>'
      '<div class="ratingbox"><div><div class="big">5,0</div><div class="stars" style="font-size:18px">★★★★★</div></div>'
      '<div><b style="font-size:18px">125 отзывов</b><div style="color:var(--ink2)">Награда «Хорошее место 2026» от Яндекс.Карт</div>'
      '<div class="aspect" style="margin-top:14px">%s</div></div></div><div class="revs">%s</div>'
      '<div style="margin-top:24px"><a class="btn" href="%s" target="_blank" rel="noopener">Читать все на Яндекс.Картах</a></div>'
      '<div style="height:30px"></div></section></div>') % (ah, rh, BRAND["route"])
    rev_ld = [{"@type":"Review","author":{"@type":"Person","name":w},"reviewRating":{"@type":"Rating","ratingValue":"5","bestRating":"5"},"reviewBody":t} for t,w in revs[:4]]
    biz = {"@context":"https://schema.org","@type":"CafeOrCoffeeShop","name":"Методика","url":SITE_URL+"/",
        "aggregateRating":{"@type":"AggregateRating","ratingValue":"5.0","reviewCount":"125","bestRating":"5"},"review":rev_ld}
    jsonld = ld(biz) + ld_breadcrumb([("Главная","/"),("Отзывы","/otzyvy/")])
    page(1, "otzyvy", "otzyvy/", "Отзывы о кофейне «Методика» в Люблино — рейтинг 5,0",
         "Отзывы гостей кофейни «Методика» рядом с ЖК «Люблинский парк»: рейтинг 5,0, 125 отзывов, «Хорошее место 2026». Кофе, персонал, атмосфера.", body, jsonld)


def build_kontakty():
    qa = [("Как добраться до кофейни?","Люблинская ул., 76к2 рядом с ЖК «Люблинский парк», несколько минут пешком от метро Братиславская."),
        ("Какие часы работы?","Ежедневно с 8:00 до 22:00."),
        ("Можно ли с собакой и детьми?","Да: pet-friendly, для собак вода и угощения, для детей — игровой уголок.")]
    body = ('<div class="wrap"><div class="crumbs" style="padding-top:22px"><a href="../">Главная</a> / Контакты</div>'
      '<section style="padding:30px 0 0"><span class="eyebrow">Как добраться</span>'
      '<h1 class="sec-h" style="font-size:clamp(30px,5vw,50px)">Кофейня рядом с метро Братиславская</h1>'
      '<div class="cgrid"><div class="cinfo">'
      '<div class="row"><div class="l">Адрес</div><div class="v">Люблинская ул., 76, корп. 2, секция 3<br><span style="font-weight:500;color:var(--ink2);font-size:14px">рядом с ЖК «Люблинский парк», ЮВАО</span></div></div>'
      '<div class="row"><div class="l">Метро</div><div class="v">Братиславская</div></div>'
      '<div class="row"><div class="l">Часы</div><div class="v">Ежедневно 8:00–22:00</div></div>'
      '<div class="row"><div class="l">Телефон</div><div class="v"><a href="tel:%s">%s</a></div></div></div>'
      '<div class="ph dark" style="height:340px;border-radius:24px"><span class="cap">карта · Люблинская, 76к2</span></div></div>'
      '<div class="cta-row" style="margin-top:22px"><a class="btn" href="%s" target="_blank" rel="noopener">Яндекс.Карты</a>'
      '<a class="btn ghost" href="%s" target="_blank" rel="noopener">2ГИС</a><a class="btn ghost" href="tel:%s">Позвонить</a></div>'
      '<div style="height:10px"></div></section></div>%s') % (
        BRAND["phone_href"], BRAND["phone"], BRAND["route"], BRAND["gis"], BRAND["phone_href"],
        faq_block(qa, "Частые вопросы", alt=True))
    jsonld = ld_localbusiness() + ld_faq(qa) + ld_breadcrumb([("Главная","/"),("Контакты","/kontakty/")])
    page(1, "kontakty", "kontakty/", "Контакты и как добраться — «Методика», Люблинская 76к2",
         "Кофейня «Методика»: Люблинская ул., 76к2 рядом с ЖК «Люблинский парк», метро Братиславская. Ежедневно 8:00–22:00, телефон, маршрут.", body, jsonld)


# ---------------- БЛОГ ----------------
ARTICLES = [
 dict(slug="gde-berem-zerno", cls="dark", title="Где мы берём зерно для «Методики»",
   desc="Спойлер: дело не в стране, а в обжарщике и проверке каждой партии. Как мы выбираем зерно для кофейни в Люблино.",
   lead="Казалось бы всё просто: выбрал «Бразилию подешевле» — готово. Но в спешелти так не работает.",
   paras=[("Не страна, а обжарщик","Вкус кофе задаёт не только страна происхождения, но и обжарщик: он подбирает профиль обжарки под конкретную партию. Плохой обжарщик «сыплет» всё в один режим — хороший раскрывает зерно."),
          ("Мы пробуем перед тем, как поставить","Каждую партию бариста дегустируют: на баланс, на сладость, на чистоту. Мы не ставим в меню кофе, который сами не выпили бы с удовольствием."),
          ("Что это даёт гостю","Поэтому <a href='../../napitki/filtr/'>фильтр-кофе</a> у нас каждый день на разном зерне и всегда без горечи, а <a href='../../napitki/kapuchino/'>капучино</a> стабильно вкусный. Это и есть методика вкуса.")]),
 dict(slug="kak-hranit-kofe", cls="", title="Как хранить кофе, чтобы он не потерял вкус",
   desc="Простые правила хранения кофе и что делаем мы в кофейне «Методика» в Люблино.",
   lead="Купили пачку хорошего зерна, открыли, сварили — а через неделю оно уже не то. Знакомо?",
   paras=[("Темнота","Свет разрушает ароматические масла. Храните кофе в непрозрачной упаковке или тёмном шкафу."),
          ("Не в холодильнике","Перепады температуры и конденсат убивают вкус быстрее всего. Лучше прохладное сухое место."),
          ("Герметичность и помол","Мелите перед завариванием, держите зерно в герметичной пачке. У нас кофемолку чистим каждый вечер, а зерно засыпаем свежее с утра.")]),
 dict(slug="chto-takoe-cupping", cls="matcha", title="Что такое cupping — профессиональная дегустация кофе",
   desc="Как бариста сравнивают зерно, что такое «колесо вкусов» и зачем это гостю кофейни в Люблино.",
   lead="Cupping — это профессиональная дегустация, по которой оценивают и выбирают зерно.",
   paras=[("Единые правила","Кофе заваривают одинаково — одинаковый помол, температура, время — чтобы сравнивать именно вкус зерна, а не способ приготовления."),
          ("Колесо вкусов","Чтобы описывать вкус, придумали «колесо вкусов»: ягоды, цитрус, шоколад, специи. Так бариста точно понимают, чем одно зерно отличается от другого."),
          ("Зачем это вам","Благодаря дегустациям мы выбираем зерно с понятным вкусом. Хотите попробовать разницу — берите <a href='../../napitki/filtr/'>фильтр</a> в разные дни.")]),
 dict(slug="sezon-matchi", cls="matcha", title="Сезон матчи: тропическая четвёрка без горечи",
   desc="Матча манго-кокос, банан-шоколад, тоник и черничная лагуна — авторское матча-меню кофейни в Люблино.",
   lead="Матча в «Методике» премиального качества — нежная, без горечи. И мы собрали тропическую четвёрку.",
   paras=[("Манго-кокос и банан-шоколад","Манго-кокос — с воздушной кокосовой пенкой, как гамак между пальм. Банан-шоколад — с сырной пенкой, неожиданно и вкусно."),
          ("Тоник и черничная лагуна","Матча-тоник с пюре манго — шипучка с кислинкой. Черничная лагуна на кокосовой воде — самый лёгкий и загадочный напиток в меню."),
          ("Где попробовать","Вся линейка — на странице <a href='../../napitki/matcha-latte/'>матчи</a>. Заходите в «Методику» рядом с ЖК «Люблинский парк».")]),
 dict(slug="kofe-na-hodu", cls="berry", title="Почему кофе «на ходу» вкуснее, чем дома",
   desc="До 80% восприятия вкуса связано с ароматом и контекстом. Немного науки вкуса от кофейни в Люблино.",
   lead="Замечали, что кофе по дороге куда-то часто кажется вкуснее? Дело не только в напитке.",
   paras=[("Аромат и движение","До 80% восприятия вкуса связано с ароматом, а лёгкая физическая активность временно усиливает чувствительность к вкусам и запахам."),
          ("Контекст и эмоции","Мозг лучше запоминает вкусы, связанные с эмоциями и новыми впечатлениями. Стакан в руке по пути на прогулку — это уже маленькое событие."),
          ("Наш вывод","Поэтому <a href='../../napitki/ice-latte/'>айс-латте</a> или <a href='../../napitki/bumble/'>бамбл</a> с собой к Люблинскому парку — это про настроение, а не «лишь бы взбодриться».")]),
]

def build_article(a):
    root = "../../"
    paras = "".join('<h2>%s</h2><p>%s</p>' % (h, t) for h, t in a["paras"])
    body = ('<div class="wrap"><div class="crumbs" style="padding-top:22px"><a href="%s">Главная</a> / <a href="%sblog/">Блог</a> / %s</div></div>'
      '<div class="wrap article"><section style="padding:24px 0 10px"><span class="eyebrow">Кофейные истории</span>'
      '<h1 style="font-size:clamp(28px,4.5vw,44px);margin:10px 0 16px">%s</h1></section>'
      '<div class="ph %s" style="height:300px;border-radius:22px;margin-bottom:26px"><span class="cap">кофейная история</span></div>'
      '<p style="font-size:19px;color:var(--ink);font-weight:600;margin:0 0 18px">%s</p>%s'
      '<div style="margin:34px 0 50px"><a class="btn ghost" href="%sblog/">← Все статьи</a> <a class="btn" href="%smenu/">Посмотреть меню</a></div></div>') % (
        root, root, a["title"], a["title"], a["cls"], a["lead"], paras, root, root)
    jsonld = (ld_article(a["title"], a["desc"], "/blog/%s/" % a["slug"]) +
              ld_breadcrumb([("Главная","/"),("Блог","/blog/"),(a["title"], "/blog/%s/" % a["slug"])]))
    page(2, "blog/"+a["slug"], "blog/", "%s | Блог кофейни «Методика»" % a["title"], a["desc"], body, jsonld, ogtype="article")


def build_blog():
    cards = ""
    for a in ARTICLES:
        cards += ('<a class="card" href="../blog/%s/"><div class="top"><div class="ph %s" style="position:absolute;inset:0"><span class="cap">кофейная история</span></div></div>'
                  '<div class="body"><h3 style="font-size:19px">%s</h3><p style="color:var(--ink2);font-size:13.5px;margin:6px 0 0">%s</p>'
                  '<div class="more" style="margin-top:12px">Читать →</div></div></a>') % (a["slug"], a["cls"], a["title"], a["desc"])
    body = ('<div class="wrap"><div class="crumbs" style="padding-top:22px"><a href="../">Главная</a> / Блог</div>'
      '<section style="padding:30px 0 0"><span class="eyebrow">Кофейные истории</span>'
      '<h1 class="sec-h" style="font-size:clamp(30px,5vw,50px)">Блог о кофе и «Методике»</h1>'
      '<p class="sec-sub">Рассказываем про зерно, матчу, сезонные напитки и культуру кофе. Кофейня рядом с ЖК «Люблинский парк».</p>'
      '<div class="cards">%s</div><div style="height:30px"></div></section></div>') % cards
    jsonld = ld_breadcrumb([("Главная","/"),("Блог","/blog/")])
    page(1, "blog", "blog/", "Блог «Кофейные истории» — кофейня «Методика» в Люблино",
         "Блог кофейни «Методика»: про зерно, матчу, сезонные напитки и культуру кофе. Кофейня рядом с ЖК «Люблинский парк».", body, jsonld)


def write_sitemap_robots():
    urls = ""
    for p in PAGES:
        urls += "  <url><loc>%s%s</loc><lastmod>%s</lastmod></url>\n" % (SITE_URL, p, BUILD_DATE)
    sm = ('<?xml version="1.0" encoding="UTF-8"?>\n'
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s</urlset>\n') % urls
    with open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(sm)
    robots = ("User-agent: *\nAllow: /\n\n"
              "User-agent: GPTBot\nAllow: /\n\nUser-agent: PerplexityBot\nAllow: /\n\n"
              "User-agent: YandexBot\nAllow: /\n\nSitemap: %s/sitemap.xml\n") % SITE_URL
    with open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(robots)


if __name__ == "__main__":
    build_home(); build_menu(); build_napitki(); build_zavtraki()
    build_dostavka(); build_about(); build_otzyvy(); build_kontakty(); build_blog()
    for d in DRINKS:
        build_drink(d)
    for a in ARTICLES:
        build_article(a)
    write_sitemap_robots()
    print("OK: %d страниц + sitemap.xml + robots.txt (noindex=%s)" % (len(PAGES), NOINDEX))
