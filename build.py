# -*- coding: utf-8 -*-
"""Генератор статического многостраничного прототипа metodika-coffee.ru.
Один шаблон + данные -> все страницы (главная, внутренние, 10 страниц напитков).
Запуск: python3 build.py  (создаёт файлы рядом со скриптом)."""
import os

OUT = os.path.dirname(os.path.abspath(__file__))

BRAND = dict(
    name="Методика",
    tagline="кофейня · Люблино",
    phone="+7 919 761-03-08",
    phone_href="+79197610308",
    addr="Люблинская ул., 76, корп. 2, Москва",
    metro="м. Братиславская · ЖК «Люблинский парк»",
    hours="Ежедневно 8:00–22:00",
    route="https://yandex.ru/maps/org/metodika/136619877108/",
    rating="5,0",
    reviews="125",
)

# ---------- НАВИГАЦИЯ ----------
NAV = [
    ("menu/", "Меню"),
    ("napitki/", "Напитки"),
    ("zavtraki/", "Завтраки"),
    ("dostavka/", "Доставка"),
    ("about/", "О кофейне"),
    ("otzyvy/", "Отзывы"),
    ("kontakty/", "Контакты"),
]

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

/* header */
header.site{position:sticky;top:0;z-index:50;background:rgba(244,237,224,.86);
  backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
.hd{display:flex;align-items:center;gap:26px;height:72px}
.logo{font-family:"Fraunces",serif;font-weight:600;font-size:25px;letter-spacing:-.02em;display:flex;flex-direction:column;line-height:1}
.logo small{font-family:"Manrope";font-weight:600;font-size:9.5px;letter-spacing:.26em;text-transform:uppercase;color:var(--ink2);margin-top:5px}
nav.main{display:flex;gap:22px;margin-left:14px;font-size:14.5px;font-weight:600}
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

/* hero */
.hero{padding:64px 0 30px;display:grid;grid-template-columns:1.05fr .95fr;gap:48px;align-items:center}
.badge{display:inline-flex;align-items:center;gap:8px;background:var(--card);border:1px solid var(--line);
  border-radius:40px;padding:7px 14px;font-size:13px;font-weight:600;color:var(--ink2)}
.badge b{color:var(--ink)}
.hero h1{font-size:clamp(40px,6vw,74px);margin:20px 0 0}
.hero .lead{font-size:18px;color:var(--ink2);max-width:30em;margin:20px 0 28px}
.cta-row{display:flex;gap:12px;flex-wrap:wrap}
.stars{color:var(--gold);letter-spacing:2px}

/* arched media placeholder */
.ph{position:relative;background:
   radial-gradient(120% 90% at 30% 10%,#caa978 0%,#b07f4a 45%,#7c5128 100%);
   color:#fff6e9;display:flex;align-items:flex-end;justify-content:flex-start;
   overflow:hidden;box-shadow:var(--shadow)}
.ph::after{content:"";position:absolute;inset:0;
  background:radial-gradient(60% 40% at 80% 20%,rgba(255,255,255,.22),transparent 60%);
  mix-blend-mode:screen}
.ph .mono{position:absolute;top:18px;right:22px;font-family:"Fraunces",serif;font-size:30px;opacity:.5}
.ph .cap{position:relative;z-index:2;font-size:12px;letter-spacing:.16em;text-transform:uppercase;
  font-weight:700;opacity:.85;margin:16px}
.ph.matcha{background:radial-gradient(120% 90% at 30% 10%,#a8b481 0%,#7c8b57 45%,#566134 100%)}
.ph.berry{background:radial-gradient(120% 90% at 30% 10%,#cf9aa0 0%,#ae6166 45%,#7a3a40 100%)}
.ph.dark{background:radial-gradient(120% 90% at 30% 10%,#5a4632 0%,#37291b 60%,#241910 100%)}
.hero-art{position:relative;height:460px}
.hero-art .ph{position:absolute;border-radius:200px 200px 28px 28px}
.hero-art .a{width:62%;height:100%;left:0;top:0}
.hero-art .b{width:44%;height:58%;right:0;top:8%;border-radius:28px;background:radial-gradient(120% 90% at 30% 10%,#a8b481,#7c8b57 60%,#566134)}
.hero-art .c{width:40%;height:46%;right:6%;bottom:0;border-radius:28px;background:radial-gradient(120% 90% at 30% 10%,#cf9aa0,#ae6166 60%,#7a3a40)}

/* sections */
section{padding:62px 0}
.eyebrow{font-size:12px;letter-spacing:.22em;text-transform:uppercase;font-weight:700;color:var(--coffee)}
.sec-h{font-size:clamp(28px,4vw,44px);margin:8px 0 0}
.sec-sub{color:var(--ink2);font-size:17px;max-width:42em;margin:14px 0 0}
.alt{background:var(--bg2)}

/* feature strip */
.feats{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-top:34px}
.feat{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:20px}
.feat .ic{font-size:22px}
.feat h3{font-size:17px;margin:10px 0 5px}
.feat p{margin:0;color:var(--ink2);font-size:13.5px}

/* drink cards */
.cards{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-top:34px}
.card{background:var(--card);border:1px solid var(--line);border-radius:20px;overflow:hidden;
  display:flex;flex-direction:column;transition:transform .25s,box-shadow .25s}
.card:hover{transform:translateY(-5px);box-shadow:var(--shadow)}
.card .top{height:140px;position:relative}
.card .body{padding:16px 17px 18px}
.card .tag{font-size:11px;letter-spacing:.12em;text-transform:uppercase;font-weight:700;color:var(--coffee)}
.card h3{font-size:21px;margin:5px 0 6px}
.card .formula{font-size:12.5px;color:var(--ink2);margin-bottom:9px}
.card .row{display:flex;align-items:center;justify-content:space-between;margin-top:auto}
.card .price{font-weight:800;font-size:15px}
.card .more{font-size:13px;font-weight:700;color:var(--coffee)}

/* menu list */
.mcat{margin-top:40px}
.mcat h3{font-size:24px;margin:0 0 4px}
.mcat .ce{color:var(--ink2);font-size:14px;margin:0 0 16px}
.mlist{display:grid;grid-template-columns:1fr 1fr;gap:2px 40px}
.mi{display:flex;gap:12px;align-items:baseline;padding:11px 0;border-bottom:1px dashed var(--line)}
.mi .n{font-weight:700}
.mi .d{color:var(--ink2);font-size:13px;flex:1}
.mi .dots{flex:1;border-bottom:1px dotted var(--line);transform:translateY(-4px)}
.mi .p{font-weight:800;white-space:nowrap}

/* two col / prose */
.two{display:grid;grid-template-columns:1fr 1fr;gap:48px;align-items:center}
.prose p{font-size:16px;color:var(--ink2)}
.prose h2{font-size:30px;margin:0 0 14px}
.pill-list{display:flex;flex-wrap:wrap;gap:9px;margin-top:18px}
.pill{background:var(--card);border:1px solid var(--line);border-radius:30px;padding:8px 15px;font-size:13.5px;font-weight:600}

/* reviews */
.revs{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:34px}
.rev{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:22px}
.rev .stars{font-size:14px}
.rev p{font-size:14.5px;margin:12px 0}
.rev .who{font-size:13px;color:var(--ink2);font-weight:700}
.ratingbox{display:flex;gap:28px;align-items:center;flex-wrap:wrap;background:var(--card);
  border:1px solid var(--line);border-radius:22px;padding:26px 30px;margin-top:30px}
.ratingbox .big{font-family:"Fraunces",serif;font-size:62px;line-height:1}
.aspect{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-top:26px}
.aspect .a{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px}
.aspect .a b{font-size:20px}
.aspect .a span{display:block;font-size:12.5px;color:var(--ink2)}

/* faq */
.faq{margin-top:30px;border-top:1px solid var(--line)}
.faq details{border-bottom:1px solid var(--line);padding:18px 0}
.faq summary{font-weight:700;font-size:17px;cursor:pointer;list-style:none;display:flex;justify-content:space-between}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:"+";color:var(--coffee);font-size:22px;line-height:1}
.faq details[open] summary::after{content:"–"}
.faq p{color:var(--ink2);margin:12px 0 0}

/* contacts */
.cgrid{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:24px}
.cinfo .row{display:flex;gap:14px;padding:16px 0;border-bottom:1px solid var(--line)}
.cinfo .row .l{font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--ink2);width:120px;font-weight:700;padding-top:2px}
.cinfo .row .v{font-weight:700;font-size:16px}

/* drink detail */
.dhero{display:grid;grid-template-columns:1fr 1fr;gap:46px;align-items:center;padding:48px 0 20px}
.dhero .ph{height:420px;border-radius:200px 200px 30px 30px}
.crumbs{font-size:13px;color:var(--ink2);padding-top:22px}
.crumbs a:hover{color:var(--coffee)}
.dmeta{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:18px}
.dmeta .b{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:16px 18px}
.dmeta .b h4{margin:0 0 6px;font-family:"Manrope";font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--coffee)}
.dmeta .b p{margin:0;font-size:14.5px;color:var(--ink2)}
.qbox{background:var(--ink);color:var(--bg);border-radius:22px;padding:30px 34px;margin-top:34px;font-family:"Fraunces",serif;font-size:24px;font-style:italic}
.qbox .au{font-family:"Manrope";font-style:normal;font-size:13px;opacity:.8;margin-top:12px;font-weight:600}

/* footer */
footer.site{background:var(--ink);color:#E8Dcc8;padding:56px 0 30px;margin-top:30px}
footer.site .top{display:grid;grid-template-columns:1.4fr 1fr 1fr;gap:30px}
footer.site .logo{color:#fff}
footer.site .logo small{color:#b59f80}
footer.site h4{font-size:12px;letter-spacing:.18em;text-transform:uppercase;color:#b59f80;margin:0 0 14px;font-family:"Manrope";font-weight:700}
footer.site a{display:block;color:#E8Dcc8;padding:5px 0;font-size:14.5px;opacity:.85}
footer.site a:hover{opacity:1;color:#fff}
footer.site .copy{border-top:1px solid #3b2c1d;margin-top:34px;padding-top:18px;font-size:12.5px;color:#9c876a}

/* mobile bar */
.mbar{display:none}

@media(max-width:920px){
  nav.main,.hd .tel{display:none}
  .hero{grid-template-columns:1fr;gap:26px}.hero-art{height:300px}
  .two,.dhero,footer.site .top{grid-template-columns:1fr;gap:26px}
  .feats,.cards,.revs,.aspect{grid-template-columns:1fr 1fr}
  .mlist,.cgrid,.dmeta{grid-template-columns:1fr}
  .mbar{display:flex;position:fixed;bottom:0;left:0;right:0;z-index:60;background:var(--ink);
    padding:9px;gap:7px;justify-content:space-around}
  .mbar a{flex:1;text-align:center;color:var(--bg);font-size:11px;font-weight:700;padding:7px 2px}
  .mbar a span{display:block;font-size:17px;margin-bottom:2px}
  body{padding-bottom:62px}
}
@media(max-width:560px){.feats,.cards,.revs,.aspect{grid-template-columns:1fr 1fr}}

/* load anim */
.rise{opacity:0;transform:translateY(16px);animation:rise .7s cubic-bezier(.2,.7,.2,1) forwards}
@keyframes rise{to{opacity:1;transform:none}}
.d1{animation-delay:.05s}.d2{animation-delay:.13s}.d3{animation-delay:.21s}.d4{animation-delay:.29s}
"""

HEAD = """<!doctype html><html lang="ru"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<meta name="robots" content="noindex,nofollow">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='7' fill='%23241B12'/%3E%3Ctext x='16' y='23' font-family='Georgia,serif' font-size='20' fill='%23C0894A' text-anchor='middle'%3EМ%3C/text%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400..700;1,9..144,400..600&family=Manrope:wght@400;600;700;800&display=swap" rel="stylesheet">
<style>__CSS__</style></head><body>"""


def header(root, active):
    links = ""
    for href, label in NAV:
        on = " on" if active == href else ""
        links += '<a class="lk%s" href="%s%s">%s</a>' % (on, root, href, label)
    return ('<header class="site"><div class="wrap hd">'
            '<a class="logo" href="%s">Методика<small>%s</small></a>'
            '<nav class="main">%s</nav><div class="sp"></div>'
            '<a class="tel" href="tel:%s">%s</a>'
            '<a class="btn sm" href="%s" target="_blank" rel="noopener">Построить маршрут</a>'
            '</div></header>') % (root or "./", BRAND["tagline"], links,
                                  BRAND["phone_href"], BRAND["phone"], BRAND["route"])


def footer(root):
    navlinks = "".join('<a href="%s%s">%s</a>' % (root, h, l) for h, l in NAV)
    return ('<footer class="site"><div class="wrap"><div class="top">'
            '<div><a class="logo" href="%s">Методика<small>кофейня · Люблино</small></a>'
            '<p style="max-width:30em;margin:16px 0 0;opacity:.8">Кофейня хорошего дня на Люблинской улице рядом с ЖК «Люблинский парк». Спешелти-кофе, матча, бабл-ти, завтраки и десерты — каждый день.</p></div>'
            '<div><h4>Навигация</h4>%s</div>'
            '<div><h4>Контакты</h4>'
            '<a href="%s">%s</a><a href="tel:%s">%s</a>'
            '<a href="%s" target="_blank" rel="noopener">Яндекс.Карты →</a>'
            '<span style="display:block;color:#b59f80;font-size:13.5px;margin-top:8px">%s</span></div>'
            '</div><div class="copy">© 2026 Методика · Люблино, ЮВАО · кофе, который становится привычкой · metodika-coffee.ru</div>'
            '</div></footer>') % (root or "./", navlinks, BRAND["route"], BRAND["addr"],
                                  BRAND["phone_href"], BRAND["phone"], BRAND["route"], BRAND["hours"])


def mbar(root):
    return ('<div class="mbar">'
            '<a href="%s" target="_blank"><span>📍</span>Маршрут</a>'
            '<a href="%smenu/"><span>☕</span>Меню</a>'
            '<a href="%sdostavka/"><span>🛵</span>Доставка</a>'
            '<a href="tel:%s"><span>📞</span>Позвонить</a></div>') % (
        BRAND["route"], root, root, BRAND["phone_href"])


def page(depth, slug_dir, active, title, desc, body):
    root = "../" * depth
    html = HEAD.format(title=title, desc=desc).replace("__CSS__", CSS)
    html += header(root, active) + body + footer(root) + mbar(root) + "</body></html>"
    d = os.path.join(OUT, slug_dir) if slug_dir else OUT
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)


def ph(cls, cap, mono="М"):
    return '<div class="ph %s"><span class="mono">%s</span><span class="cap">%s</span></div>' % (cls, mono, cap)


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
    return ('<a class="card" href="%snapitki/%s/"><div class="top">%s</div>'
            '<div class="body"><span class="tag">%s</span><h3>%s</h3>'
            '<div class="formula">%s</div><div class="row"><span class="price">от %s ₽</span>'
            '<span class="more">Подробнее →</span></div></div></a>') % (
        root, d["slug"], ph(d["cls"], "фото · "+d["name"]).replace('class="ph','class="ph" style="height:100%"').replace(' style="height:100%"',''),
        d["tag"], d["name"], d["formula"], d["price"])


def drink_card2(d, root):
    inner = '<div class="ph %s" style="position:absolute;inset:0;border-radius:0"><span class="cap">фото · %s</span></div>' % (d["cls"], d["name"])
    return ('<a class="card" href="%snapitki/%s/"><div class="top">%s</div>'
            '<div class="body"><span class="tag">%s</span><h3>%s</h3>'
            '<div class="formula">%s</div><div class="row"><span class="price">от %s ₽</span>'
            '<span class="more">Подробнее →</span></div></div></a>') % (
        root, d["slug"], inner, d["tag"], d["name"], d["formula"], d["price"])


# ---------------- СТРАНИЦА НАПИТКА ----------------
def build_drink(d):
    root = "../../"
    rel = "".join(drink_card2(DMAP[s], root) for s in d["related"] if s in DMAP)
    art = '<div class="ph %s" style="height:420px;border-radius:200px 200px 30px 30px"><span class="mono">М</span><span class="cap">фото · %s</span></div>' % (d["cls"], d["name"])
    body = (
      '<div class="wrap"><div class="crumbs"><a href="%s">Главная</a> / <a href="%smenu/">Меню</a> / <a href="%snapitki/">Напитки</a> / %s</div></div>'
      '<div class="wrap"><div class="dhero">'
      '<div><span class="eyebrow">%s</span>'
      '<h1 style="font-size:clamp(34px,5vw,58px);margin:10px 0 0">%s<br><span class="ital">в Люблино</span></h1>'
      '<div class="formula" style="font-size:15px;margin:16px 0 0;color:var(--ink2)">%s</div>'
      '<p class="lead" style="margin:14px 0 22px">%s</p>'
      '<div style="font-size:22px;font-weight:800;margin-bottom:18px">от %s ₽</div>'
      '<div class="cta-row"><a class="btn" href="%s" target="_blank" rel="noopener">Построить маршрут</a>'
      '<a class="btn ghost" href="%sdostavka/">Заказать доставку</a></div></div>'
      '%s</div>'
      '<div class="dmeta">'
      '<div class="b"><h4>Какой на вкус</h4><p>%s</p></div>'
      '<div class="b"><h4>Кому подойдёт</h4><p>%s</p></div>'
      '<div class="b"><h4>С чем попробовать</h4><p>%s</p></div>'
      '<div class="b"><h4>Где выпить</h4><p>%s · %s. %s</p></div>'
      '</div>'
      '<div class="qbox">«%s»<div class="au">%s</div></div>'
      '<section style="padding:46px 0 10px"><p class="prose" style="max-width:50em;color:var(--ink2)">%s</p></section>'
      '</div>'
      '<section class="alt"><div class="wrap"><span class="eyebrow">Попробуйте ещё</span>'
      '<h2 class="sec-h">Похожие напитки</h2><div class="cards" style="grid-template-columns:repeat(3,1fr)">%s</div></div></section>'
    ) % (root, root, root, d["name"], d["tag"], d["name"], d["formula"], d["short"], d["price"],
         BRAND["route"], root, art, d["taste"], d["who"], d["pairs"], BRAND["addr"], BRAND["metro"], BRAND["hours"],
         d["quote"], d["author"], d["seo"], rel)
    title = "%s в Люблино — кофейня «Методика» рядом с ЖК Люблинский парк" % d["name"]
    desc = d["short"]
    page(2, "napitki/"+d["slug"], "napitki/", title, desc, body)


# ---------------- ГЛАВНАЯ ----------------
def build_home():
    root = ""
    feats = [
        ("☕","Фильтр на ротации зерна","Каждый день новое зерно из разных стран — Эфиопия, Кения. Чистый вкус без горечи."),
        ("🐾","Pet-friendly","Для собак — вода и угощения. Заходите с питомцем по пути на прогулку."),
        ("🧸","Детский уголок","Маленькая игровая зона — удобно зайти семьёй с детьми."),
        ("🎲","Настолки и Wi-Fi","Большой выбор игр, розетки и быстрый интернет — можно работать и зависать."),
    ]
    fhtml = "".join('<div class="feat rise d%d"><div class="ic">%s</div><h3>%s</h3><p>%s</p></div>' % (i+1,ic,t,p) for i,(ic,t,p) in enumerate(feats))
    cards = "".join(drink_card2(d, root) for d in DRINKS[:8])
    revs = [
        ("В МЕТОДИКЕ настоящий культ кофе. Каждый день варят фильтр на разном зерне — такой вкусный фильтр первый раз пробую.","Саша Щ., Кофеман"),
        ("Обожаю их капучино — нежный, пенка идеальная, никогда не горчит. Вечером беру декаф.","Полина С."),
        ("Огромный выбор настольных игр, подсели на матча-меню, а бабл-ти с кофе — прикольная штука.","Катарина Е."),
    ]
    rhtml = "".join('<div class="rev"><div class="stars">★★★★★</div><p>«%s»</p><div class="who">%s · Яндекс.Карты</div></div>' % (t,w) for t,w in revs)
    faqs = [
        ("Где вы находитесь?","Люблинская ул., 76, корп. 2 (секция 3), рядом с ЖК «Люблинский парк», в нескольких минутах от метро Братиславская."),
        ("Можно с собакой?","Да, мы pet-friendly. Для собак всегда есть вода и угощения."),
        ("Можно прийти с ноутбуком поработать?","Конечно. Есть розетки, быстрый Wi-Fi, удобные кресла и тихая атмосфера."),
        ("Есть доставка?","Да, оформить доставку можно через Яндекс.Еду — кофе, завтраки и десерты привезут по району."),
        ("Чем вы отличаетесь от соседних кофеен?","Спешелти-кофе и фильтр на ротации зерна каждый день, церемониальная матча, авторские напитки и рейтинг 5,0 на Яндекс.Картах."),
    ]
    fqhtml = "".join('<details%s><summary>%s</summary><p>%s</p></details>' % (" open" if i==0 else "",q,a) for i,(q,a) in enumerate(faqs))
    body = (
      '<div class="wrap"><div class="hero">'
      '<div><span class="badge rise"><span class="stars">★★★★★</span> <b>%s</b> · %s отзывов · «Хорошее место 2026»</span>'
      '<h1 class="rise d1">Методика <span class="ital">хорошего кофе</span> в Люблино</h1>'
      '<p class="lead rise d2">Уютная кофейня на Люблинской улице рядом с ЖК «Люблинский парк». Спешелти-кофе, матча, бабл-ти, завтраки и десерты — каждый день, у вашего дома.</p>'
      '<div class="cta-row rise d3"><a class="btn" href="%s" target="_blank" rel="noopener">Построить маршрут</a>'
      '<a class="btn ghost" href="menu/">Посмотреть меню</a>'
      '<a class="btn ghost" href="dostavka/">Доставка</a></div></div>'
      '<div class="hero-art rise d2"><div class="ph a"><span class="mono">М</span><span class="cap">фото · кофе с собой</span></div>'
      '<div class="ph b"><span class="cap">матча</span></div><div class="ph c"><span class="cap">десерт</span></div></div>'
      '</div></div>'
      # feats
      '<section style="padding-top:18px"><div class="wrap"><span class="eyebrow">Почему сюда возвращаются</span>'
      '<h2 class="sec-h">Не просто рядом — по-настоящему своё место</h2><div class="feats">%s</div></div></section>'
      # drinks
      '<section class="alt"><div class="wrap"><span class="eyebrow">Витрина настроений</span>'
      '<h2 class="sec-h">Напитки, ради которых выходят из дома</h2>'
      '<p class="sec-sub">У каждого напитка — своя формула вкуса. Нажмите, чтобы узнать подробнее.</p>'
      '<div class="cards">%s</div>'
      '<div style="margin-top:24px"><a class="btn ghost" href="napitki/">Все напитки →</a> <a class="btn ghost" href="menu/">Полное меню →</a></div></div></section>'
      # atmosphere
      '<section><div class="wrap two"><div>'
      '<span class="eyebrow">Атмосфера</span><h2 class="sec-h" style="margin-bottom:14px">Тёплый свет, живые детали, ваш ритм</h2>'
      '<p class="prose">Спешелти-кофе на свежем зерне, церемониальная матча и бабл-ти с тапиокой. Можно остаться с ноутбуком, прийти с ребёнком или зайти с питомцем по дороге на прогулку к парку.</p>'
      '<div class="pill-list"><span class="pill">кофе с собой</span><span class="pill">можно с ноутбуком</span><span class="pill">pet-friendly</span><span class="pill">детский уголок</span><span class="pill">настольные игры</span><span class="pill">вода с цитрусом</span></div></div>'
      '<div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;height:380px">'
      '%s%s%s%s</div></div></section>'
      # reviews
      '<section class="alt"><div class="wrap"><span class="eyebrow">Что говорят соседи</span>'
      '<h2 class="sec-h">Рейтинг 5,0 — и за дело</h2><div class="revs">%s</div>'
      '<div style="margin-top:22px"><a class="btn ghost" href="otzyvy/">Все отзывы →</a></div></div></section>'
      # delivery + map row
      '<section><div class="wrap two">'
      '<div><span class="eyebrow">Как добраться</span><h2 class="sec-h" style="margin-bottom:14px">Ваш кофейный маршрут на Люблинской</h2>'
      '<div class="cinfo"><div class="row"><div class="l">Адрес</div><div class="v">Люблинская ул., 76, к.2</div></div>'
      '<div class="row"><div class="l">Метро</div><div class="v">Братиславская</div></div>'
      '<div class="row"><div class="l">Часы</div><div class="v">Ежедневно 8:00–22:00</div></div>'
      '<div class="row"><div class="l">Телефон</div><div class="v">%s</div></div></div>'
      '<div class="cta-row" style="margin-top:18px"><a class="btn" href="%s" target="_blank" rel="noopener">Построить маршрут</a><a class="btn ghost" href="dostavka/">Доставка</a></div></div>'
      '<div class="ph dark" style="height:360px;border-radius:24px"><span class="cap">карта · Люблинская, 76к2</span></div></div></section>'
      # faq
      '<section class="alt"><div class="wrap" style="max-width:820px"><span class="eyebrow">Вопросы</span>'
      '<h2 class="sec-h">Коротко о главном</h2><div class="faq">%s</div></div></section>'
      # seo text
      '<section><div class="wrap" style="max-width:860px"><h2 style="font-size:24px">Кофейня в Люблино рядом с ЖК «Люблинский парк»</h2>'
      '<p class="prose">«Методика» — это кофейня на Люблинской улице рядом с ЖК «Люблинский парк» в районе Люблино, ЮВАО. К нам удобно зайти за кофе с собой по пути на прогулку, перед работой или после встречи рядом с Братиславской. В меню — капучино, латте, раф, фильтр-кофе на ротации зерна, матча, бабл-ти, айс-латте, десерты и лёгкие завтраки.</p>'
      '<p class="prose">Если ищете, где выпить кофе в Люблино или кофейню у дома рядом с Братиславской, «Методика» рядом каждый день. Готовим напитки на свежем зерне, делаем церемониальную матчу и бабл-ти с тапиокой, а кофе с собой собираем быстро. Можно остаться с ноутбуком, прийти с ребёнком или зайти с питомцем.</p></div></section>'
    ) % (BRAND["rating"], BRAND["reviews"], BRAND["route"], fhtml, cards,
         ph("","фото · фасад"), ph("matcha","фото · бариста"), ph("berry","фото · десерты"), ph("dark","фото · столик у окна"),
         rhtml, BRAND["phone"], BRAND["route"], fqhtml)
    page(0, "", "", "Методика — кофейня в Люблино рядом с ЖК Люблинский парк",
         "Уютная кофейня на Люблинской улице рядом с ЖК «Люблинский парк». Спешелти-кофе, фильтр на ротации зерна, матча, бабл-ти, завтраки. Рейтинг 5,0. Кофе с собой и доставка.", body)


# ---------------- МЕНЮ ----------------
MENU = [
 ("Кофе классика","свежее зерно, эспрессо-база",[
   ("Капучино","250 ₽"),("Флэт уайт","270 ₽"),("Американо","220 ₽"),("Латте","300 ₽"),("Раф","370 ₽"),("Фильтр-кофе","220 ₽")]),
 ("Авторские напитки","фирменные сочетания",[
   ("Огненный тропик","420 ₽"),("Латте Малина в шоколаде","370 ₽"),("Латте Шоколадная халва","390 ₽"),("Латте Синнабон","380 ₽"),("Сырный латте","380 ₽"),("Раф Медовый / Арахисовый","380–400 ₽")]),
 ("Холодные","айс, тоники, бамблы",[
   ("Бамбл (5 вкусов сока)","360 ₽"),("Эспрессо-тоник","300 ₽"),("Айс-латте","310 ₽"),("Фраппучино карамель/клубника","440 ₽")]),
 ("Матча","церемониальная, без горечи",[
   ("Айс матча-латте","360 ₽"),("Матча манго-кокос","450 ₽"),("Матча банан-шоколад","450 ₽"),("Матча Черничная лагуна","440 ₽"),("Матча-тоник с манго","410 ₽")]),
 ("Бабл-ти","с джус-боллами и тапиокой",[
   ("Клубничное облако","470 ₽"),("Матча весенний сад","470 ₽")]),
 ("Какао и горячий шоколад","",[
   ("Какао","290 ₽"),("Малиновый какао","400 ₽"),("Горячий шоколад","250 ₽"),("Горячий шоколад Спешел","300 ₽")]),
 ("Чай и лимонады","",[
   ("Чай в чайнике","270 ₽"),("Облепиховый / Ягодный","390 ₽"),("Пунш Манго-Облепиха","420 ₽"),("Мохито","370 ₽")]),
 ("Завтраки","готовим прямо в кофейне",[
   ("Каша 5 злаков","160 ₽"),("Каша ягодная","210 ₽"),("Сырники","240 ₽"),("Блины с ветчиной и сыром","390 ₽")]),
 ("Вафли бельгийские","",[
   ("Малиновый рай","450 ₽"),("Воздушный банан","450 ₽"),("Ореховая фантазия","450 ₽")]),
 ("Сэндвичи и пицца","",[
   ("Сэндвич в ассортименте","370 ₽"),("Гриль-чиз Цезарь / Тунец","480 ₽"),("Круассан с красной рыбой","440 ₽"),("Ролл Цезарь / фирменный","370 ₽"),("Римская пицца (6 видов)","700 ₽")]),
 ("Десерты","витрина обновляется",[
   ("Кейкпопс","270 ₽"),("Трубочка со сгущёнкой","220 ₽"),("Тарталетка с голубикой","410 ₽"),("Черничный торт","390 ₽"),("Макаронс (11 видов)","140 ₽"),("Торты на заказ","по запросу")]),
 ("Зерно навынос","помол в подарок",[
   ("Q Profit — Бразилия + Эфиопия","1100 ₽ / 200 г")]),
]

def build_menu():
    cats = ""
    for title, ce, items in MENU:
        rows = "".join('<div class="mi"><span class="n">%s</span><span class="dots"></span><span class="p">%s</span></div>' % (n,p) for n,p in items)
        cats += '<div class="mcat"><h3>%s</h3>%s<div class="mlist">%s</div></div>' % (
            title, ('<p class="ce">%s</p>' % ce) if ce else '<div style="height:8px"></div>', rows)
    body = ('<div class="wrap"><div class="crumbs" style="padding-top:22px"><a href="../">Главная</a> / Меню</div>'
      '<section style="padding:30px 0 10px"><span class="eyebrow">Меню и цены</span>'
      '<h1 class="sec-h" style="font-size:clamp(32px,5vw,52px)">Меню кофейни «Методика»</h1>'
      '<p class="sec-sub">Спешелти-кофе на свежем зерне, матча, бабл-ти, завтраки и десерты. Цены актуальны на сайте, витрина десертов обновляется. Люблинская, 76к2 рядом с ЖК «Люблинский парк».</p>'
      '<div class="cta-row" style="margin-top:20px"><a class="btn" href="../dostavka/">Заказать доставку</a><a class="btn ghost" href="%s" target="_blank" rel="noopener">Построить маршрут</a></div>'
      '%s'
      '<div style="height:50px"></div></section></div>') % (BRAND["route"], cats)
    page(1, "menu", "menu/", "Меню и цены — кофейня «Методика» в Люблино",
         "Полное меню кофейни «Методика» с ценами: кофе, матча, бабл-ти, завтраки, десерты, пицца. Люблинская, 76к2 рядом с ЖК «Люблинский парк».", body)


# ---------------- НАПИТКИ (хаб) ----------------
def build_napitki():
    cards = "".join(drink_card2(d, "../") for d in DRINKS)
    body = ('<div class="wrap"><div class="crumbs" style="padding-top:22px"><a href="../">Главная</a> / Напитки</div>'
      '<section style="padding:30px 0 10px"><span class="eyebrow">Напитки</span>'
      '<h1 class="sec-h" style="font-size:clamp(32px,5vw,52px)">Кофе и авторские напитки в Люблино</h1>'
      '<p class="sec-sub">От классического капучино до фильтра на ротации зерна, церемониальной матчи и бабл-ти. Выберите напиток — расскажем про вкус, кому подойдёт и с чем попробовать.</p>'
      '<div class="cards">%s</div><div style="height:30px"></div></section></div>') % cards
    page(1, "napitki", "napitki/", "Напитки — кофе, матча, бабл-ти в Люблино | Методика",
         "Кофе, матча, бабл-ти и авторские напитки в кофейне «Методика» рядом с ЖК «Люблинский парк». Капучино, раф, фильтр, бамбл, айс-латте.", body)


# ---------------- ЗАВТРАКИ ----------------
def build_zavtraki():
    body = ('<div class="wrap"><div class="crumbs" style="padding-top:22px"><a href="../">Главная</a> / Завтраки</div>'
      '<section style="padding:30px 0 0"><div class="two"><div>'
      '<span class="eyebrow">Завтраки</span><h1 class="sec-h" style="font-size:clamp(30px,5vw,50px);margin-bottom:14px">Где позавтракать в Люблино</h1>'
      '<p class="prose">Каши варим прямо в кофейне, сырники подаём со сгущёнкой, манго или ягодным топпингом. Добавьте к завтраку капучино, раф или фильтр на зерне дня — и спокойное утро рядом с ЖК «Люблинский парк» обеспечено.</p>'
      '<div class="cta-row" style="margin-top:18px"><a class="btn" href="%s" target="_blank" rel="noopener">Как добраться</a><a class="btn ghost" href="../dostavka/">Доставка завтрака</a></div></div>'
      '<div class="ph" style="height:340px;border-radius:24px"><span class="cap">фото · сырники и кофе</span></div></div></section>'
      '<section><div class="wrap" style="padding:0"><div class="mcat"><h3>Меню завтраков</h3><div class="mlist">'
      '<div class="mi"><span class="n">Каша 5 злаков</span><span class="dots"></span><span class="p">160 ₽</span></div>'
      '<div class="mi"><span class="n">Каша 5 злаков ягодная</span><span class="dots"></span><span class="p">210 ₽</span></div>'
      '<div class="mi"><span class="n">Сырники (сгущёнка / манго / ягоды)</span><span class="dots"></span><span class="p">240 ₽</span></div>'
      '<div class="mi"><span class="n">Блины с ветчиной и сыром</span><span class="dots"></span><span class="p">390 ₽</span></div>'
      '<div class="mi"><span class="n">Вафли бельгийские (3 вида)</span><span class="dots"></span><span class="p">450 ₽</span></div>'
      '<div class="mi"><span class="n">Сэндвичи и круассаны</span><span class="dots"></span><span class="p">от 370 ₽</span></div>'
      '</div></div></div></section>') % BRAND["route"]
    page(1, "zavtraki", None, "Завтраки в Люблино — где позавтракать | кофейня Методика",
         "Завтраки в кофейне «Методика» рядом с ЖК «Люблинский парк»: каши, сырники, блины, вафли и сэндвичи. Где позавтракать в Люблино у Братиславской.", body)


# ---------------- МАТЧА / страница перенаправляет смыслово на напитки (внутренняя) уже есть через napitki; пропустим, но добавим dostavka/about/otzyvy/kontakty/blog ----------------
def build_dostavka():
    steps = [("1","Выберите «Методику»","Найдите кофейню «Методика» в приложении Яндекс.Еда — мы доставляем по Люблино и району Братиславской."),
             ("2","Соберите заказ","Кофе, авторские напитки, завтраки и десерты — всё из нашего меню."),
             ("3","Получите быстро","Привезём тёплым и аккуратно упакованным. Кофе с собой — без потери темпа утра.")]
    sh = "".join('<div class="feat"><div class="ic" style="font-family:Fraunces;font-size:26px;color:var(--coffee)">%s</div><h3>%s</h3><p>%s</p></div>' % (n,t,p) for n,t,p in steps)
    body = ('<div class="wrap"><div class="crumbs" style="padding-top:22px"><a href="../">Главная</a> / Доставка</div>'
      '<section style="padding:30px 0 0"><span class="eyebrow">Доставка</span>'
      '<h1 class="sec-h" style="font-size:clamp(30px,5vw,50px)">Доставка кофе и завтраков в Люблино</h1>'
      '<p class="sec-sub">Не успеваете зайти? Привезём кофе, завтраки и десерты «Методики» к вам — через Яндекс.Еду, по Люблино и району Братиславской.</p>'
      '<div class="cta-row" style="margin-top:20px"><a class="btn" href="#" >Заказать в Яндекс.Еде</a><a class="btn ghost" href="../menu/">Посмотреть меню</a></div>'
      '<div class="feats" style="grid-template-columns:repeat(3,1fr)">%s</div>'
      '<p class="prose" style="max-width:50em;margin-top:30px">Доставка работает в часы кофейни — ежедневно с 8:00 до 22:00. Минимальный заказ и зону доставки уточняйте в приложении Яндекс.Еда. Кофейня находится на Люблинской улице, 76к2 рядом с ЖК «Люблинский парк».</p>'
      '<div style="height:30px"></div></section></div>') % sh
    page(1, "dostavka", None, "Доставка кофе и завтраков в Люблино — Методика (Яндекс.Еда)",
         "Доставка кофе, завтраков и десертов из кофейни «Методика» по Люблино через Яндекс.Еду. Рядом с ЖК «Люблинский парк», ежедневно 8:00–22:00.", body)


def build_about():
    body = ('<div class="wrap"><div class="crumbs" style="padding-top:22px"><a href="../">Главная</a> / О кофейне</div>'
      '<section style="padding:30px 0 0"><div class="two"><div>'
      '<span class="eyebrow">О кофейне</span><h1 class="sec-h" style="font-size:clamp(30px,5vw,52px);margin-bottom:14px">Спешелти-кофе у дома в Люблино</h1>'
      '<p class="prose">«Методика» — это про методику вкуса. Мы варим спешелти-кофе на свежеобжаренном зерне и каждый день меняем зерно для фильтра: сегодня Эфиопия с ягодными нотами, завтра Кения. Бариста пробуют каждую партию, чтобы в чашке всегда был баланс — без горечи и случайностей.</p>'
      '<p class="prose">Это тёплое «третье место» рядом с ЖК «Люблинский парк»: сюда удобно зайти утром за кофе с собой, остаться с ноутбуком, прийти с ребёнком или заглянуть с собакой по пути на прогулку.</p>'
      '<div class="pill-list"><span class="pill">спешелти-кофе</span><span class="pill">фильтр на ротации зерна</span><span class="pill">церемониальная матча</span><span class="pill">pet-friendly</span><span class="pill">детский уголок</span><span class="pill">настольные игры</span><span class="pill">Wi-Fi и розетки</span><span class="pill">программа лояльности UDS</span></div></div>'
      '<div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;height:420px">%s%s%s%s</div></div></section>'
      '<section class="alt"><div class="wrap"><span class="eyebrow">Чем мы гордимся</span><h2 class="sec-h">Методика вкуса — в деталях</h2>'
      '<div class="feats"><div class="feat"><div class="ic">🫘</div><h3>Зерно от обжарщика</h3><p>Работаем со спешелти-зерном, проверяем каждую партию на дегустации.</p></div>'
      '<div class="feat"><div class="ic">🍵</div><h3>Матча премиум</h3><p>Церемониальная матча без горечи — классическая, айс и авторские сочетания.</p></div>'
      '<div class="feat"><div class="ic">⭐</div><h3>Рейтинг 5,0</h3><p>«Хорошее место 2026» и 125 отзывов на Яндекс.Картах — почти все о кофе и людях.</p></div>'
      '<div class="feat"><div class="ic">💧</div><h3>Забота о госте</h3><p>Бесплатная вода с цитрусом, угощения для собак, тёплое отношение к каждому.</p></div></div></div></section>') % (
        ph("dark","фото · фасад"), ph("","фото · бар"), ph("matcha","фото · матча"), ph("berry","фото · десерты"))
    page(1, "about", None, "О кофейне «Методика» — спешелти-кофе в Люблино",
         "Кофейня «Методика» рядом с ЖК «Люблинский парк»: спешелти-кофе, фильтр на ротации зерна, церемониальная матча, pet-friendly, детский уголок, настолки. Рейтинг 5,0.", body)


def build_otzyvy():
    asp = [("100%","Кофе"),("99%","Напитки"),("100%","Персонал"),("100%","Атмосфера")]
    ah = "".join('<div class="a"><b>%s</b><span>%s</span></div>' % (v,n) for v,n in asp)
    revs = [
        ("Перерыл все кофейни в округе, но для работы лучше этого места не нашёл. Тихо, розетки есть, вайфай летает. А главное — фильтр-кофе каждый день на разном зерне.","Гибискус, Кофеман"),
        ("В МЕТОДИКЕ настоящий культ кофе. Каждый день варят фильтр на разном зерне — объездила пол-Москвы, но такой вкусный фильтр первый раз пробую.","Саша Щелкунова"),
        ("Обожаю их капучино — нежный, пенка идеальная, никогда не горчит. Вечером беру декаф, к нему трубочку со сгущёнкой.","Полина Сергиенко"),
        ("Теперь все наши посиделки с друзьями — только здесь. Огромный выбор настольных игр, подсели на матча-меню, бабл-ти с кофе — прикольная штука.","Катарина Ерохина"),
        ("Очень любят собачек, всегда есть для них бесплатная вода и угощения. Сутра проснулся, гуляю с собакой — сразу к ним.","Владимир Рожков"),
        ("Великолепная атмосфера и вкуснейший кофе. Встречают с улыбкой, дополнительный заряд хорошего настроения на день.","Алёна Городовиченко"),
    ]
    rh = "".join('<div class="rev"><div class="stars">★★★★★</div><p>«%s»</p><div class="who">%s · Яндекс.Карты</div></div>' % (t,w) for t,w in revs)
    body = ('<div class="wrap"><div class="crumbs" style="padding-top:22px"><a href="../">Главная</a> / Отзывы</div>'
      '<section style="padding:30px 0 0"><span class="eyebrow">Отзывы</span>'
      '<h1 class="sec-h" style="font-size:clamp(30px,5vw,50px)">Что говорят гости</h1>'
      '<div class="ratingbox"><div><div class="big">5,0</div><div class="stars" style="font-size:18px">★★★★★</div></div>'
      '<div><b style="font-size:18px">125 отзывов</b><div style="color:var(--ink2)">Награда «Хорошее место 2026» от Яндекс.Карт</div>'
      '<div class="aspect" style="margin-top:14px">%s</div></div></div>'
      '<div class="revs">%s</div>'
      '<div style="margin-top:24px"><a class="btn" href="%s" target="_blank" rel="noopener">Читать все на Яндекс.Картах</a></div>'
      '<div style="height:30px"></div></section></div>') % (ah, rh, BRAND["route"])
    page(1, "otzyvy", None, "Отзывы о кофейне «Методика» в Люблино — рейтинг 5,0",
         "Отзывы гостей кофейни «Методика» рядом с ЖК «Люблинский парк»: рейтинг 5,0, 125 отзывов, «Хорошее место 2026». Кофе, персонал, атмосфера.", body)


def build_kontakty():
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
      '<a class="btn ghost" href="%s" target="_blank" rel="noopener">2ГИС</a>'
      '<a class="btn ghost" href="tel:%s">Позвонить</a></div>'
      '<div style="height:40px"></div></section></div>') % (
        BRAND["phone_href"], BRAND["phone"], BRAND["route"],
        "https://2gis.ru/moscow/search/Методика%20кофе%20Люблинская%2076", BRAND["phone_href"])
    page(1, "kontakty", "kontakty/", "Контакты и как добраться — кофейня Методика, Люблинская 76к2",
         "Кофейня «Методика»: Люблинская ул., 76к2 рядом с ЖК «Люблинский парк», метро Братиславская. Ежедневно 8:00–22:00, телефон, маршрут.", body)


def build_blog():
    posts = [
        ("Где мы берём зерно для «Методики»","Спойлер: дело не в стране, а в обжарщике и проверке каждой партии.","dark"),
        ("Как хранить кофе, чтобы он не потерял вкус","Темнота, не в холодильнике, герметичность — простые правила и что делаем мы.",""),
        ("Что такое cupping — профессиональная дегустация","Как бариста сравнивают зерно и собирают «колесо вкусов».","matcha"),
        ("Сезон матчи открыт: тропическая четвёрка","Манго-кокос, банан-шоколад, тоник и черничная лагуна — без горечи.","matcha"),
        ("Почему кофе «на ходу» вкуснее, чем дома","До 80% восприятия вкуса связано с ароматом и контекстом.","berry"),
    ]
    cards = ""
    for t,d,c in posts:
        cards += ('<a class="card" href="#"><div class="top"><div class="ph %s" style="position:absolute;inset:0;border-radius:0"><span class="cap">кофейная история</span></div></div>'
                  '<div class="body"><h3 style="font-size:19px">%s</h3><p style="color:var(--ink2);font-size:13.5px;margin:6px 0 0">%s</p>'
                  '<div class="more" style="margin-top:12px">Читать →</div></div></a>') % (c,t,d)
    body = ('<div class="wrap"><div class="crumbs" style="padding-top:22px"><a href="../">Главная</a> / Блог</div>'
      '<section style="padding:30px 0 0"><span class="eyebrow">Кофейные истории</span>'
      '<h1 class="sec-h" style="font-size:clamp(30px,5vw,50px)">Блог о кофе и «Методике»</h1>'
      '<p class="sec-sub">Рассказываем про зерно, матчу, сезонные напитки и культуру кофе — то же, что в нашем Telegram, только подробно. Контент наполняется через админку.</p>'
      '<div class="cards">%s</div><div style="height:30px"></div></section></div>') % cards
    page(1, "blog", None, "Блог «Кофейные истории» — кофейня Методика в Люблино",
         "Блог кофейни «Методика»: про зерно, матчу, сезонные напитки и культуру кофе. Кофейня рядом с ЖК «Люблинский парк».", body)


if __name__ == "__main__":
    build_home(); build_menu(); build_napitki(); build_zavtraki()
    build_dostavka(); build_about(); build_otzyvy(); build_kontakty(); build_blog()
    for d in DRINKS:
        build_drink(d)
    print("OK: главная + 8 внутренних + %d напитков" % len(DRINKS))
