# -*- coding: utf-8 -*-
"""
Generatorul site-ului Kristine Maia.

Rulează din folderul website:   python3 build_site.py
Scrie din nou toate paginile (index, free, shop, live, about, brands, legal)
cu același header și footer. Stilul e în assets/style.css, iar JavaScript-ul
(meniul, formularele, contorul de pe prima pagină) în assets/site.js.

În textele de mai jos poți scrie {TWITCH}, {INSTA}, {LINKTREE}, {KM_INSTA},
{EMAIL} sau {BOOK}: se înlocuiesc automat cu linkurile din LINKS.
"""
import html as _html
import os
import time

# versiunea fișierelor CSS/JS: se schimbă la fiecare build, ca browserele să nu păstreze varianta veche
VER = time.strftime("%Y%m%d%H%M")

OUT = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------------
# Linkurile. Le schimbi aici și se schimbă pe toate paginile.
# ---------------------------------------------------------------------
LINKS = {
    "TWITCH": "https://www.twitch.tv/kristinemaia",
    "INSTA": "https://www.instagram.com/kristinemaia11/",
    "LINKTREE": "https://linktr.ee/kristinemaia",
    "EMAIL": "kristinemaia527@gmail.com",
    # TODO: pune linkul exact al produsului gratuit din Payhip, după ce îl creezi (marți 20 oct)
    "PAYHIP": "https://payhip.com/b/myR5B",
    # TODO: linkul cărții pe Amazon, după ce actualizezi oferta în KDP
    "AMAZON": "#TODO-link-amazon",
    # TODO: înlocuiește cu linkul real de programare și plată (Calendly + Stripe sau Payhip)
    "BOOK": "#TODO-link-programare-si-plata",
    # Lista de așteptare pentru coaching. Când faci produsul gratuit pe Payhip
    # („1:1 online coaching: waitlist”, 0 €), pui aici linkul lui (payhip.com/b/...).
    "COACHING": "mailto:kristinemaia527@gmail.com?subject=1%3A1%20online%20coaching%20waitlist",
    # Lista de așteptare pentru Custom Program (abonamentul cu programul personalizat). Când există pe Payhip, pui linkul aici.
    "CLUB": "mailto:kristinemaia527@gmail.com?subject=Custom%20Program%20waitlist",
    # Linkul de cumpărare pentru Custom Program. GOL până vine răspunsul scris (contabila + avocatul):
    # atunci butonul de după quiz e formularul de waitlist. La lansare pui aici https://payhip.com/b/gWIHB.
    "BUY": "https://payhip.com/b/gWIHB",
    # Conversația directă pe Instagram (butonul de chat o oferă până conectăm Tawk.to)
    "IG_DM": "https://ig.me/m/kristinemaia11",
}

# Chatul live (Tawk.to). Din codul „Widget Code” primit de la Tawk.to copiezi linkul din s1.src,
# de forma https://embed.tawk.to/XXXXXXXX/YYYYYYY, și îl pui aici. Gol = butonul de chat
# oferă Instagram și email (merge și fără Tawk.to).
TAWK_SRC = ""

FONTS = (
    '<link rel="preconnect" href="https://fonts.googleapis.com">'
    '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
    '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,800&family=Figtree:wght@400;500;600;700&display=swap">'
)

# Meniul de sus (legal.html e doar în footer)
NAV = [
    ("index.html", "Home"),
    ("training.html", "Training"),
    ("about.html", "About"),
    ("shop.html", "Shop"),
    ("free.html", "Free routines"),
    ("guides.html", "Form guides"),
    ("live.html", "Live"),
    ("brands.html", "For brands"),
]


def fill(html):
    """Înlocuiește {TWITCH}, {EMAIL} etc. cu linkurile din LINKS și pune formularele de waitlist."""
    html = html.replace("@@JOIN@@", join_html()).replace("@@COACH_FORM@@", wl_form(
        "coaching", "Leave your email: you hear first when spots open, with founding-client pricing.", "Join the coaching waitlist"))
    for key, value in LINKS.items():
        html = html.replace("{" + key + "}", value)
    return html


NAV_RO = [
    ("index.html", "Acasă"),
    ("about.html", "Despre"),
    ("shop.html", "Magazin"),
    ("free.html", "Rutine gratuite"),
    ("guides.html", "Ghiduri de formă"),
    ("live.html", "Live"),
    ("brands.html", "Pentru branduri"),
]


# Limba: engleza e limba site-ului; pentru celelalte limbi, traducerea automată Google pornește doar când
# vizitatorul alege o limbă (până atunci nu se încarcă nimic de la Google). Chestionarul are translate="no",
# ca răspunsurile despre sănătate să nu ajungă la Google și notele de siguranță să rămână exacte.
LANGS = [("ro", "Română"), ("es", "Español"), ("de", "Deutsch"), ("fr", "Français"), ("it", "Italiano"), ("pt", "Português"),
         ("tr", "Türkçe"), ("pl", "Polski"), ("nl", "Nederlands"), ("hu", "Magyar"), ("ru", "Русский"), ("uk", "Українська"),
         ("ar", "العربية"), ("hi", "हिन्दी"), ("ja", "日本語"), ("ko", "한국어"), ("zh-CN", "中文")]
LANG_LI = ('<li class="lang notranslate" translate="no"><label class="lang-l"><span class="vh">Language</span>'
           '<select id="lang-sel" aria-label="Language: automatic translation"><option value="en">EN · English</option>'
           + "".join('<option value="%s">%s</option>' % (c, n) for c, n in LANGS) + '</select></label></li>')


def header(cur, lang):
    ro = lang == "ro"
    nav = NAV_RO if ro else NAV
    items = "".join(
        '<li><a href="%s"%s%s>%s</a></li>' % (href, ' aria-current="page"' if href == cur else "",
                                               ' hreflang="en"' if ro else "", text)
        for href, text in nav
    )
    return (
        '<a class="skip" href="#main">' + ("Sari la conținut" if ro else "Skip to content") + '</a>\n'
        '<header class="top"><div class="wrap top-in">\n'
        '  <a class="brand" href="index.html">Kristine <span>Maia</span></a>\n'
        '  <button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav-links">' + ("Meniu" if ro else "Menu") + '</button>\n'
        '  <nav aria-label="' + ("Principal" if ro else "Main") + '"><ul class="nav" id="nav-links">' + items + LANG_LI + '</ul></nav>\n'
        "</div></header>"
    )


# Textele din footer. Poți scrie liniștită și semnul % în ele.
FOOT = {
    "en": {"tag": "Mobility, recovery and good food for people who sit all day.", "explore": "Explore",
           "follow": "Follow", "all": "All links", "legal": "Legal &amp; privacy",
           "free": "Free routines", "guides": "Form guides", "shop": "Shop", "about": "About", "brands": "For brands",
           "note": "Not medical advice. If something hurts, check with a doctor."},
    "ro": {"tag": "Mobilitate, recuperare și mâncare bună pentru cei care stau toată ziua pe scaun.", "explore": "Explorează",
           "follow": "Urmărește", "all": "Toate linkurile", "legal": "Legal și confidențialitate",
           "free": "Rutine gratuite", "guides": "Ghiduri de formă", "shop": "Magazin", "about": "Despre", "brands": "Pentru branduri",
           "note": "Conținutul nu înlocuiește un consult medical."},
}


def footer(lang):
    t = FOOT["ro" if lang == "ro" else "en"]
    html = """
<footer class="foot">
  <div class="wrap">
    <div class="foot-grid">
      <div><a class="brand" href="index.html">Kristine <span>Maia</span></a><p>{tag}</p></div>
      <div><h2>{explore}</h2><ul>
        <li><a href="training.html">Training</a></li>
        <li><a href="about.html">{about}</a></li>
        <li><a href="shop.html">{shop}</a></li>
        <li><a href="free.html">{free}</a></li>
        <li><a href="guides.html">{guides}</a></li>
        <li><a href="live.html">Live</a></li>
        <li><a href="brands.html">{brands}</a></li>
        <li><a href="legal.html">{legal}</a></li>
      </ul></div>
      <div><h2>{follow}</h2><ul>
        <li><a href="{TWITCH}">Twitch</a></li>
        <li><a href="{INSTA}">Instagram</a></li>
        <li><a href="{LINKTREE}">{all}</a></li>
      </ul></div>
    </div>
    <div class="legal"><span>&copy; <span id="year">2026</span> Kristine Maia</span><span>{note}</span></div>
  </div>
</footer>"""
    for key, value in t.items():
        html = html.replace("{" + key + "}", value)
    return html


# Butonul de chat (colțul din dreapta jos). Cu TAWK_SRC: deschide chatul live (Tawk.to se încarcă abia la apăsare).
# Fără: un mic panou cu Instagram și email.
CHAT = (
    '<div class="dm notranslate" id="dm" translate="no" data-tawk="%s">'
    '<div class="dm-panel" id="dm-panel" role="dialog" aria-labelledby="dm-h" hidden>'
    '<p class="dm-h" id="dm-h">Message me</p>'
    '<p class="small muted">Questions about training, your program or your form? I usually reply within 24 hours.</p>'
    '<a class="btn" href="{IG_DM}" target="_blank" rel="noopener">Message me on Instagram</a>'
    '<a class="btn alt" href="mailto:{EMAIL}?subject=Hi%%20Kristine">Email me</a>'
    '</div>'
    '<button class="dm-btn" id="dm-btn" type="button" aria-expanded="false" aria-controls="dm-panel">'
    '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 5h16v11H9l-5 4z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/></svg>'
    '<span>Chat with me</span></button></div>'
) % TAWK_SRC


# Pop-up-ul pentru Custom Program: apare o dată (apoi după 7 zile), după 12 secunde sau la jumătatea paginii. Nu apare pe training.html.
# Formularele de waitlist (Netlify Forms): merg pe orice telefon, fără aplicație de email.
# Se trimit doar numele, emailul, planul (traseu, nivel, loc, zile) și nota; răspunsurile de sănătate, vârsta, înălțimea și greutatea NU.
def wl_form(form, label, button, extra=""):
    return ('<form class="wl" name="%s" method="POST" data-netlify="true" netlify-honeypot="bot-field" action="/thanks.html">'
            '<input type="hidden" name="form-name" value="%s"><p hidden><label>Leave empty: <input name="bot-field"></label></p>%s'
            '<label class="small" style="display:block;margin:0 0 8px">%s</label>'
            '<div class="row-btns" style="align-items:center"><input class="qin" type="text" name="name" autocomplete="given-name" placeholder="First name" style="max-width:200px">'
            '<input class="qin" type="email" name="email" required autocomplete="email" placeholder="you@email.com" style="max-width:280px">'
            '<button class="btn" type="submit">%s</button></div>'
            '<p class="small wl-ok" hidden><b>You\'re on the list 💗</b> I\'ll email you as soon as it opens.</p>'
            '<p class="small wl-err" hidden>Something went wrong. Please try again, or message me on Instagram.</p></form>') % (form, form, extra, label, button)
def join_html():
    """După quiz: la lansare (LINKS["BUY"] completat) butonul de cumpărare; până atunci, formularul de waitlist."""
    if LINKS.get("BUY"):
        return ('<div class="row-btns"><a class="btn" id="r-join" href="%s">Try 7 days free</a></div>'
                '<p class="small muted" style="margin:8px 0 0"><b>7 days free, then $15/month.</b> '
                'After you join, you open your program on kristinemaia.com and build this plan in one minute.</p>') % LINKS["BUY"]
    hidden = ''.join('<input type="hidden" name="%s">' % n for n in ("plan", "level", "where", "days", "note"))
    return wl_form("waitlist", "Join the waitlist: I'll email you when it opens (founding price for the first 50).",
                   "Join the waitlist", hidden).replace('<form class="wl"', '<form class="wl" id="r-wl"', 1)

WL_JS = """<script>
(function(){
  [].forEach.call(document.querySelectorAll('form.wl'),function(f){
    f.addEventListener('submit',function(e){
      e.preventDefault();
      var ok=f.querySelector('.wl-ok'),er=f.querySelector('.wl-err'),b=f.querySelector('button[type=submit]');
      b.disabled=true; er.hidden=true;
      fetch('/',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:new URLSearchParams(new FormData(f)).toString()})
        .then(function(r){ if(!r.ok) throw 0; ok.hidden=false; b.textContent='Done ✓'; })
        .catch(function(){ er.hidden=false; b.disabled=false; });
    });
  });
})();
</script>"""

from lu_showcase import lu_showcase

POPUP = """
<div class="cp-pop" id="cp-pop" role="dialog" aria-modal="false" aria-labelledby="cp-h" hidden>
  <button class="cp-x" id="cp-x" type="button" aria-label="Close">×</button>
  <img src="assets/level-up-thumb.jpg" alt="Level Up" width="320" height="320" style="width:100%;height:auto;border-radius:14px;margin:0 0 12px;display:block">
  <p class="kicker">Level Up · now open</p>
  <p class="cp-h" id="cp-h">Get your custom training plan</p>
  <p class="small muted">Answer a few quick questions and see your plan: your goal, gym or home, your time. Every workout step by step, with videos and a timer.</p>
  <a class="btn" href="training.html#quiz">Take the 2-minute quiz</a>
</div>
<style>
.cp-pop{position:fixed;z-index:60;right:max(16px,env(safe-area-inset-right,0px));bottom:calc(84px + env(safe-area-inset-bottom,0px));width:min(360px,calc(100vw - 32px));background:#fff;color:#2B2431;border-radius:20px;padding:20px 20px 18px;box-shadow:0 18px 50px rgba(43,36,49,.22);border:1px solid #EDE2EA}
.cp-pop .cp-h{font-family:"Bricolage Grotesque",sans-serif;font-weight:800;font-size:23px;line-height:1.1;margin:6px 0 8px}
.cp-pop .btn{display:block;text-align:center;margin-top:14px}
.cp-x{position:absolute;top:8px;right:10px;border:0;background:none;font-size:26px;line-height:1;color:#5C5466;cursor:pointer;padding:6px}
@media (prefers-reduced-motion:no-preference){.cp-pop:not([hidden]){animation:cpin .35s ease-out}@keyframes cpin{from{opacity:0;transform:translateY(16px)}}}
</style>
<script>
(function(){var p=document.getElementById('cp-pop');if(!p)return;var k='km-cp-pop',now=Date.now(),seen=0;
try{seen=+localStorage.getItem(k)||0}catch(e){}if(now-seen<7*864e5)return;
var shown=false;function show(){if(shown)return;shown=true;p.hidden=false;try{localStorage.setItem(k,String(Date.now()))}catch(e){}}
setTimeout(show,12000);window.addEventListener('scroll',function(){if(window.scrollY>(document.body.scrollHeight-window.innerHeight)*0.5)show()},{passive:true});
document.getElementById('cp-x').addEventListener('click',function(){p.hidden=true});
document.addEventListener('keydown',function(e){if(e.key==='Escape')p.hidden=true});})();
</script>"""


# Pentru Google: cine e Kristine Maia și care sunt profilurile ei oficiale (apar împreună în căutare).
SITE = "https://kristinemaia.com/"
SCHEMA = (
    '<script type="application/ld+json">'
    '{"@context":"https://schema.org","@type":"Person","name":"Kristine Maia","url":"https://kristinemaia.com/",'
    '"jobTitle":"Fitness creator and Twitch Partner",'
    '"description":"Fitness creator and Twitch Partner. Workouts, mobility and nutrition for gamers and people who sit all day.",'
    '"knowsAbout":["Fitness","Mobility","Nutrition","Gaming","Streaming"],'
    '"sameAs":["https://www.twitch.tv/kristinemaia","https://www.instagram.com/kristinemaia11/",'
    '"https://www.tiktok.com/@kristinemaia11"]}'
    "</script>\n"
)
SITEMAP_PAGINI = ["index.html", "training.html", "about.html", "free.html", "guides.html", "live.html", "shop.html", "brands.html"]


def page(fname, title, desc, body, lang="en", cur=None):
    html = (
        '<!doctype html>\n<html lang="%(lang)s">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'
        "<title>%(title)s</title>\n"
        '<meta name="description" content="%(desc)s">\n'
        '<meta property="og:title" content="%(title)s">\n'
        '<meta property="og:description" content="%(desc)s">\n'
        '<meta name="theme-color" content="#FFF9F6">\n'
        '<link rel="canonical" href="%(url)s">\n<meta property="og:url" content="%(url)s">\n'
        "%(schema)s"
        "%(fonts)s\n"
        '<link rel="stylesheet" href="assets/style.css?v=%(ver)s">\n'
        "</head>\n<body>\n%(header)s\n<main id=\"main\">\n%(body)s\n</main>\n%(footer)s\n%(chat)s\n"
        '<script src="assets/site.js?v=%(ver)s"></script>\n</body>\n</html>\n'
    ) % {
        "lang": lang,
        "url": SITE + ("" if fname == "index.html" else fname),
        "schema": SCHEMA if fname in ("index.html", "about.html") else "",
        "title": _html.escape(title),
        "desc": _html.escape(desc),
        "fonts": FONTS,
        "header": header(cur or fname, lang),
        "body": body.strip("\n"),
        "footer": footer(lang),
        "chat": CHAT + WL_JS + ("" if fname == "training.html" else POPUP),
        "ver": VER,
    }
    with open(os.path.join(OUT, fname), "w", encoding="utf-8") as f:
        f.write(fill(html))


# ---------------------------------------------------------------------
# Banda roz cu PDF-ul gratuit (apare pe mai multe pagini).
# Câmpul de email are id="email" (butonul din contor pune cursorul acolo).
# ---------------------------------------------------------------------
def free_band(title="Start with five minutes.", extra="", chat="Five minutes, one printable page."):
    # chat = replica mică de deasupra titlului; pune chat="" ca să nu apară. Poți scrie și %.
    html = """
<!-- PDF-ul gratuit: 5-minute desk stretch (Payhip) -->
<section class="free" id="free" aria-labelledby="free-title">
  <div class="wrap free-grid">
    <p class="five" aria-hidden="true">5:00</p>
    <div class="free-copy">
      {chat_line}
      <h2 id="free-title">{title}</h2>
      <p>The free 5-minute desk stretch. All four spots on one printable page: neck, shoulders, wrists and hips, from your chair.</p>
      <div class="free-act">
        <img class="pdf-prev" src="assets/pdf-preview.jpg" alt="Preview of the free 5-minute desk stretch PDF" width="200" height="283" loading="lazy">
        <div>
          <a class="btn" href="{PAYHIP}">Get the free PDF</a>
          <p class="fine">Free, instant download. No spam.{extra}</p>
        </div>
      </div>
    </div>
  </div>
</section>
"""
    chat_line = '<p class="chat-line"><span class="who">kristinemaia</span> ' + chat + '</p>' if chat else ''
    return (html.replace("{chat_line}", chat_line).replace("{title}", title)
                .replace("{extra}", (" " + extra) if extra else ""))


LIST_PERKS = "Download it and you'll also be the first to hear about new workouts and offers."

# Programul de pe Twitch. data-day: 1 = luni, 3 = miercuri, 5 = vineri (pentru „Today / Next up”).
# Duminica nu are data-day, pentru că e doar în unele săptămâni.
WEEK_HOME = """
      <p class="streams-intro">My streams change from day to day. You might find a workout, a mobility session, yoga, cooking, gaming, just chatting, or simply good vibes.</p>
      <ul class="topics" aria-label="What happens on stream">
        <li>Workouts</li><li>Mobility</li><li>Yoga</li><li>Cooking</li><li>Gaming</li><li>Just chatting</li><li>Good vibes</li>
      </ul>"""


# =====================================================================
# 1. PRIMA PAGINĂ (index.html)
#    Contorul: textele și exercițiile sunt în assets/site.js (BANDS, MOVES).
#    Link care pornește sliderul de la 10 ore: index.html#10h
# =====================================================================
home = """
<!-- 0. Banda mare de sus: te trimite la quiz (1 dec 2026) -->
<section class="hx" aria-labelledby="hx-title">
  <div class="wrap hx-grid">
    <div>
      <p class="kicker">Level Up · my training program</p>
      <h1 id="hx-title">Your plan, built for <em>you</em>, in 2 minutes.</h1>
      <p class="lead">Answer a few questions and get your week: gym or home, 10 to 40 minutes, every exercise on video, step by step on your phone.</p>
      <div class="hx-btns"><a class="btn" href="training.html#quiz">Build my plan →</a> <a class="btn alt" href="training.html#inside">See what's inside</a></div>
      <ul class="hx-chips"><li>🎥 every exercise filmed by me</li><li>🌍 6 languages</li><li>7 days free · then $15/month</li></ul>
    </div>
    <div class="hx-media">
      <img class="hx-photo" src="assets/training-lunge.jpg" alt="Kristine training with dumbbells" width="900" height="1125">
      <img class="hx-phone" src="assets/level-up-timer.jpg" alt="The program on a phone: an exercise with its timer" width="390" height="844" loading="lazy">
      <span class="hx-badge">2-min quiz ✨</span>
    </div>
  </div>
</section>

<!-- 1. Contorul: câte ore ai stat azi? -->
<section class="hero" aria-labelledby="q-title">
  <div class="wrap hero-grid">
    <div class="q">
      <p class="kicker">A 60-second check-in</p>
      <h2 id="q-title">How many hours did you <em>sit</em> today?</h2>
      <p class="hint">Drag the slider. I'll be honest back.</p>
    </div>

    <div class="meter" id="meter" data-mode="count">
      <div class="stage">
        <svg class="fig" viewBox="0 0 240 190" aria-hidden="true" focusable="false" fill="none" stroke-linecap="round" stroke-linejoin="round">
          <ellipse cx="124" cy="183" rx="114" ry="6" fill="#C6E6D6"/>
          <path d="M150 104H234M224 104V180M213 104V94" stroke="#7E95B6" stroke-width="5"/>
          <rect x="207" y="58" width="12" height="38" rx="3" fill="#fff" stroke="#7E95B6" stroke-width="4"/>
          <rect x="160" y="97" width="32" height="5" rx="2.5" fill="#7E95B6"/>
          <path d="M34 56L46 126M42 131H104M72 131V166M50 172H94" stroke="#8B7DB0" stroke-width="6"/>
          <circle cx="52" cy="177" r="4" fill="#8B7DB0"/><circle cx="92" cy="177" r="4" fill="#8B7DB0"/>
          <path id="f-legs" d="M62 124L124 126L124 174L140 174" stroke="#2B2431" stroke-width="9"/>
          <path id="f-spine" d="M62 124Q56 94 62 62" stroke="#2B2431" stroke-width="10"/>
          <path id="f-arm" d="M62 62L86 100L168 98" stroke="#2B2431" stroke-width="8"/>
          <path id="f-neck" d="M62 62L68 36" stroke="#2B2431" stroke-width="8"/>
          <g id="f-head" transform="translate(68 36)">
            <circle r="16" fill="#2B2431"/>
            <path d="M-14 -3Q-1 -36 15 -6" stroke="#A23D66" stroke-width="4.5"/>
            <ellipse cx="-4" cy="2" rx="6" ry="8.5" fill="#E59BB9" stroke="#A23D66" stroke-width="3"/>
          </g>
        </svg>
        <div class="readout">
          <div class="m-count"><p class="big"><span id="h-out">8</span><small>h</small></p><p class="sub" id="m-out">480 min in a chair</p></div>
          <div class="m-break"><p class="big" id="clock">0:15</p><p class="sub" id="step">Move 1 of 4</p></div>
          <div class="m-done"><p class="big">+1<small>min</small></p><p class="sub">back to you</p></div>
        </div>
      </div>

      <div class="m-count">
        <label class="sr" for="hrs">Hours sitting today</label>
        <input type="range" id="hrs" class="nudge" min="0" max="16" step="1" value="8" aria-valuetext="8 hours">
        <div class="ticks" aria-hidden="true"><span>0</span><span>4</span><span>8</span><span>12</span><span>16+</span></div>
      </div>
      <p class="chat m-count"><span class="who">kristinemaia</span><span class="say" id="verdict">A full workday. Your hips have been folded at 90° for 480 minutes. Let's open them.</span></p>
      <p class="plan m-count" id="plan">Your minute: <b>Seated figure-4 · Chin tucks · Shoulder blade squeeze · Wrist stretch</b></p>
      <button class="btn m-count" id="go" type="button">Give 1 minute back</button>

      <div class="segs m-break" aria-hidden="true"><i></i><i></i><i></i><i></i></div>
      <p class="move m-break" id="move">Seated figure-4</p>
      <p class="cue m-break" id="cue">Ankle on the opposite knee, sit tall, hinge forward slightly from the hips. Switch sides halfway.</p>
      <div class="row m-break"><button class="btn" id="pause" type="button">Pause</button><button class="link-btn" id="stop" type="button">Stop</button></div>

      <p class="chat m-done" id="done-chat" tabindex="-1"><span class="who">kristinemaia</span><span class="say" id="done-line">Notice anything? That's 1 of 480 minutes back.</span></p>
      <p class="m-done">Tomorrow, try the 5-minute version. It's free.</p>
      <a class="btn m-done" href="#free" id="to-free">Get the free desk stretch</a>
      <p class="next m-done"><a href="training.html">Want more? Build your custom program</a></p>
      <p class="spots m-done"><span>Which spot complained most?</span><a href="free.html#neck">Neck</a><a href="free.html#wrists">Wrists</a><a href="free.html#hips">Hips</a></p>
      <p class="m-done"><button class="link-btn" id="again" type="button">Do it again</button></p>

      <p class="note">Gentle range only, stop if anything hurts. Not medical advice.</p>
      <p class="sr" id="say" aria-live="polite"></p>
    </div>

    <div class="intro">
      <p>I'm <strong>Kristine</strong>. I studied Physical Education and Sport and coach mobility. When I game on Twitch, we stop for a 2-minute stretch every hour. Your turn.</p>
      <p class="small"><a href="#free">Or skip to the free 5-minute desk stretch</a></p>
    </div>
  </div>
</section>
""" + lu_showcase("home") + free_band("Now make it <em>five</em> minutes.", LIST_PERKS, chat="Want the longer one on paper?") + """
<!-- 3. Când un minut nu e destul: ce urmează (waitlist) -->
<section class="more" aria-labelledby="more-title">
  <div class="wrap">
    <div class="block-head">
      <p class="kicker">When a minute isn't enough</p>
      <h2 id="more-title">Want to go further?</h2>
    </div>
    <div class="more-grid">
      <article class="offer" id="program-home">
        <h3>Level Up: your custom program</h3>
        <p class="price">7 days free<small>then $15/month</small></p>
        <p>Answer a 2-minute quiz and get a plan built around how much you sit: less stiff, stronger or leaner, at home or at the gym. Follow-along videos with me, 10 to 40 minutes.</p>
        <p class="fine">General exercise and education. Not medical advice.</p>
        <a class="btn" href="training.html">Take the quiz</a>
      </article>
      <div class="soon">
        <p class="kicker">Now open</p>
        <p><strong>Level Up</strong>, my training program, is open: try it free for 7 days, then $15/month. Take the quiz, see your plan, then join.</p>
        <p class="mt-s">Also coming: <strong>1:1 coaching</strong> for a small group: training and nutrition coaching built around your week, with feedback on your form.</p>
        <p class="all"><a href="{BUY}">Join Level Up</a> · <a href="shop.html#coaching">Coaching waitlist</a> · <a href="shop.html">See the shop</a></p>
      </div>
    </div>
  </div>
</section>

<!-- 4. Cine sunt + săptămâna pe Twitch -->
<section class="me" aria-labelledby="me-title">
  <div class="wrap me-grid">
    <div class="bio">
      <div class="hi">
        <span class="mono"><img src="assets/kristine.jpg" alt="Kristine Maia smiling" width="72" height="72"></span>
        <p class="kicker">Who's counting</p>
      </div>
      <h2 id="me-title">Hi, I'm Kristine. I sit for a living too.</h2>
      <p>Twitch Partner, 72K followers, 5 years live. My chat kept telling me about stiff necks, sore wrists and whatever food was closest. So we work on it together, a few minutes at a time.</p>
      <ul class="creds">
        <li>Studied Physical Education and Sport</li>
        <li>Mobility &amp; recovery coach</li>
      </ul>
      <p><a class="tl" href="about.html">More about me</a></p>
    </div>

    <div class="week">
      <p class="kicker">Live on Twitch</p>
      <h3>What's on stream.</h3>
""" + WEEK_HOME + """
      <p class="small muted">Streams are announced on my <a href="{TWITCH}/schedule">Twitch schedule</a>.</p>
      <a class="btn" href="{TWITCH}">Follow on Twitch</a>
    </div>
  </div>
</section>
"""
page(
    "index.html",
    "Kristine Maia · Fitness, Nutrition & Gaming",
    "Kristine Maia: fitness creator and Twitch Partner. Workouts, mobility and simple food for gamers and people who sit all day, plus the Level Up training program.",
    home,
)


# =====================================================================
# 2. RUTINELE GRATUITE (free.html) · exercițiile și dozele rămân la fel
# =====================================================================
free = """
<section class="wrap page-head">
  <p class="kicker">Free routines · no sign-up</p>
  <h1>Which spot <em>complained</em> most?</h1>
  <p class="lead">Three short routines, three moves each. Move slowly, stay in a comfortable range and stop if anything feels sharp.</p>
  <nav class="jump" aria-label="Pick a routine"><a class="dw dw-mint" href="#neck">Neck</a><a class="dw dw-pink" href="#wrists">Wrists</a><a class="dw dw-blue" href="#hips">Hips</a></nav>
  <p class="small"><a href="#free">Prefer it on one page? Get the free 5-minute desk stretch</a></p>
</section>

<section class="wrap routines" aria-label="Routines">
  <article class="routine r-mint" id="neck">
    <div class="routine-head"><p class="kicker">Routine 1 · 3 minutes</p><h2>Neck after 4 hours of gaming</h2><img class="routine-photo" src="assets/routine-neck.jpg" alt="Kristine doing a chin tuck on a chair, seen from the side" width="340" height="340" loading="lazy"></div>
    <ol class="moves">
      <li><strong>Chin tucks</strong><span>Sit tall. Slide your chin straight back without tilting your head, hold 2 seconds, release.</span><span class="dose">8 slow reps</span></li>
      <li><strong>Side neck stretch</strong><span>Drop one ear toward your shoulder. Hold the chair seat with the other hand to keep that shoulder down.</span><span class="dose">20–30 s per side</span></li>
      <li><strong>Shoulder blade squeeze</strong><span>Pull your shoulder blades back and down, hold 3 seconds, release.</span><span class="dose">10 reps</span></li>
    </ol>
  </article>
  <article class="routine r-pink" id="wrists">
    <div class="routine-head"><p class="kicker">Routine 2 · 3 minutes</p><h2>Wrists for mouse and keyboard</h2><img class="routine-photo" src="assets/routine-wrists.jpg" alt="A wrist stretch: one hand gently pulling the fingers back" width="340" height="340" loading="lazy"></div>
    <ol class="moves">
      <li><strong>Wrist flexor stretch</strong><span>Arm straight in front, palm facing forward, fingers up. Gently pull your fingers back with the other hand.</span><span class="dose">20 s per hand</span></li>
      <li><strong>Wrist extensor stretch</strong><span>Arm straight, palm down. Gently press the back of your hand toward you.</span><span class="dose">20 s per hand</span></li>
      <li><strong>Tendon glides</strong><span>Open hand, hook fist, full fist, flat fist, straight fingers. Move slowly through each shape.</span><span class="dose">5 rounds</span></li>
    </ol>
  </article>
  <article class="routine r-blue" id="hips">
    <div class="routine-head"><p class="kicker">Routine 3 · 4 minutes</p><h2>Hips after a long stream</h2><p class="tag-line">Needs a bit of floor</p><img class="routine-photo" src="assets/routine-hips.jpg" alt="Kristine doing a seated figure-4 hip stretch on a chair" width="340" height="340" loading="lazy"></div>
    <ol class="moves">
      <li><strong>Half-kneeling hip flexor stretch</strong><span>One knee down on a cushion. Squeeze the glute of the back leg and shift your hips forward a little.</span><span class="dose">30 s per side</span></li>
      <li><strong>Seated figure-4</strong><span>Ankle on the opposite knee, sit tall, hinge forward slightly from the hips.</span><span class="dose">30 s per side</span></li>
      <li><strong>Glute bridge</strong><span>On your back, knees bent. Push through your heels and lift your hips, pause at the top.</span><span class="dose">10 slow reps</span></li>
    </ol>
  </article>
  <p class="notice">Not medical advice. These are general mobility exercises. If you have pain, an injury or a medical condition, check with a doctor first.</p>
</section>
""" + free_band("Want it all on <em>one</em> page?", LIST_PERKS, chat="")
page(
    "free.html",
    "Free Desk Stretch Routines · Kristine Maia",
    "Free mobility routines for neck, wrists and hips after long hours at the desk, plus the free 5-minute desk stretch PDF.",
    free,
)


# =====================================================================
# 2b. TRAINING (training.html): chestionarul care potrivește planul (versiunea 2).
#    Răspunsurile rămân în browser (nu se trimit nicăieri).
#    Până se deschide clubul, butoanele duc la lista de așteptare (LINKS["CLUB"]).
# =====================================================================
# Ce spun oamenii (pe training.html). Doar mesaje REALE, cu acordul scris al omului.
# Format: ("textul exact, scurtat dacă e nevoie", "prenumele sau inițiala", "ce a lucrat cu tine").
# Cât timp lista e goală, secțiunea nu apare pe site.
# Biblioteca de exerciții (clipurile scurte din assets/video, făcute cu studio/montaj/web_video.py)
LIBRARY = [
    ("Warm-up", [("incalzire-coarda", "Jump rope"), ("incalzire-cercuri-brate", "Arm circles"), ("incalzire-cercuri-sold", "Hip circles"),
                 ("incalzire-leg-swings", "Leg swings"), ("incalzire-leg-swings-lateral", "Lateral leg swings"),
                 ("incalzire-gambe", "Calf & hamstring stretch"), ("incalzire-respiratie", "Reset breathing"),
                 ("incalzire-mars-pe-loc", "March in place"), ("incalzire-step-jack", "Step jacks"), ("incalzire-jumping-jacks", "Jumping jacks"),
                 ("incalzire-inchworm", "Inchworm")]),
    ("Mobility", [("mobilitate-cat-cow-v2", "Cat-cow"), ("mobilitate-open-book-v3a", "Open book"),
                  ("mobilitate-worlds-greatest-stretch", "World's greatest stretch"), ("mobilitate-90-90-v2", "90/90 hip switch"),
                  ("mobilitate-flexori-sold", "Kneeling hip flexor stretch"), ("mobilitate-childs-pose", "Child's pose reach"),
                  ("mobilitate-deep-squat-hold", "Deep squat hold"), ("mobilitate-cobra", "Cobra stretch"), ("mobilitate-triceps", "Triceps stretch"),
                  ("mobilitate-extensie-toracica", "Thoracic extension on a bench"), ("mobilitate-rasucire-sezut", "Seated spinal twist")]),
    ("Legs", [("picioare-genuflexiune", "Bodyweight squat"), ("picioare-goblet-a", "Goblet squat"), ("picioare-goblet-b", "Dumbbell sumo squat"),
              ("picioare-fandare-inapoi", "Reverse lunge"), ("picioare-fandare-inainte", "Forward lunge"), ("picioare-split-a", "Split squat"),
              ("picioare-varfuri", "Calf raises"), ("picioare-wall-sit", "Wall sit"),
              ("picioare-glute-bridge", "Glute bridge"), ("picioare-hip-thrust", "Hip thrust"), ("picioare-rdl", "Romanian deadlift")]),
    ("Back", [("spate-lat-pulldown", "Lat pulldown"), ("spate-face-pull", "Face pull"), ("spate-ramat-gantera", "One-arm dumbbell row"),
              ("spate-fluturari-inverse", "Reverse fly"), ("spate-swimmers", "Prone swimmers")]),
    ("Push, shoulders & arms", [("impins-flotare-inclinata", "Incline push-up"), ("impins-flotare", "Push-up"), ("impins-umeri-gantere", "Seated shoulder press"),
              ("umeri-ridicari-laterale", "Lateral raise"), ("brate-biceps-curl", "Biceps curl")]),
    ("Core", [("core-plank", "Plank"), ("core-plank-leg-lift", "Plank with leg lift"), ("core-bird-dog", "Bird dog"), ("core-plank-lateral", "Side plank"),
              ("core-high-plank", "High plank"), ("core-dead-bug", "Dead bug"), ("core-tabletop-crunch", "Tabletop crunch"), ("core-russian-twist", "Russian twist"),
              ("core-hollow-hold", "Hollow hold")]),
    ("Neck & wrists", [("gat-chin-tucks-sezut", "Chin tucks"), ("gat-lateral", "Neck side stretch"), ("gat-semicercuri", "Neck half circles"),
              ("incheieturi-palma-sus", "Wrist stretch, palm up"), ("incheieturi-palma-jos", "Wrist stretch, palm down"), ("incheieturi-cercuri", "Wrist circles")]),
    ("Cardio", [("cardio-banda", "Incline walk"), ("cardio-spinning", "Spin bike"), ("cardio-bicicleta-spatar", "Recumbent bike"), ("cardio-skaters", "Skaters")]),
]

def vclip(name, title, cls="vcard"):
    """un clip care pornește singur, fără sunet, când ajunge pe ecran (și se oprește când iese)"""
    return ('<figure class="%s"><video muted loop playsinline preload="none" data-auto poster="assets/video/%s.jpg" aria-label="%s, demo video">'
            '<source src="assets/video/%s.mp4" type="video/mp4"></video><figcaption>%s</figcaption></figure>') % (cls, name, _html.escape(title), name, _html.escape(title))

# Pe site arătăm doar o previzualizare (câte un clip din fiecare grupă); toate clipurile sunt în program, pe Payhip.
PREVIEW = [("incalzire-coarda", "Jump rope", "Warm-up"), ("mobilitate-worlds-greatest-stretch", "World's greatest stretch", "Mobility"),
           ("picioare-goblet-a", "Goblet squat", "Legs"), ("picioare-hip-thrust", "Hip thrust", "Legs"),
           ("spate-lat-pulldown", "Lat pulldown", "Back"), ("impins-umeri-gantere", "Seated shoulder press", "Push"),
           ("core-dead-bug", "Dead bug", "Core"), ("gat-chin-tucks-sezut", "Chin tucks", "Neck & wrists"),
           ("cardio-banda", "Incline walk", "Cardio"), ("mobilitate-cat-cow-v2", "Cat-cow", "Mobility")]

def library_html():
    total = sum(len(items) for _, items in LIBRARY)
    groups = " · ".join(g for g, _ in LIBRARY)
    grid = "".join(vclip(n, "%s · %s" % (t, g)) for n, t, g in PREVIEW)
    return ('<div class="vgrid">%s</div>'
            '<p class="lead mt-s">A preview of %d moves out of %d+ inside the program: %s, each one filmed in the gym, with home versions.</p>'
            '<div class="row-btns"><a class="btn" href="#quiz">Build my program</a></div>') % (grid, len(PREVIEW), total, groups)


TESTIMONIALS = []

def testimonials_html():
    if not TESTIMONIALS:
        return ""
    items = "".join('<figure class="quote"><blockquote>%s</blockquote><figcaption>%s · %s</figcaption></figure>' % t for t in TESTIMONIALS)
    return '<h3 class="mt-s">What people say</h3><div class="quotes">%s</div>' % items

def q_radio(name, legend, opts, hint="", extra=""):
    o = "".join('<label class="opt"><input type="radio" name="%s" value="%s"><span>%s</span></label>' % (name, v, t) for v, t in opts)
    h = '<p class="small muted">%s</p>' % hint if hint else ""
    return '<fieldset class="qf"%s><legend><span class="qn"></span>%s</legend>%s<div class="opts">%s</div></fieldset>' % (extra, legend, h, o)

def q_check(name, legend, opts, hint="", extra=""):
    o = "".join('<label class="opt"><input type="checkbox" name="%s" value="%s"><span>%s</span></label>' % (name, v, t) for v, t in opts)
    h = '<p class="small muted">%s</p>' % hint if hint else ""
    return '<fieldset class="qf"%s><legend><span class="qn"></span>%s</legend>%s<div class="opts">%s</div></fieldset>' % (extra, legend, h, o)

def q_input(name, legend, kind="text", hint="", attrs=""):
    h = '<p class="small muted">%s</p>' % hint if hint else ""
    if kind == "textarea":
        field = '<textarea class="qin" name="%s" rows="3" maxlength="600"%s></textarea>' % (name, attrs)
    else:
        field = '<input class="qin" type="%s" name="%s"%s>' % (kind, name, attrs)
    return '<fieldset class="qf"><legend><span class="qn"></span>%s</legend>%s<div class="opts">%s</div></fieldset>' % (legend, h, field)

QUIZ = "".join([
    ('<fieldset class="qf"><legend><span class="qn"></span>Your program language</legend>'
     '<p class="small muted">Your workouts, exercise names and instructions will be in this language. You can change it later in the program.</p>'
     '<div class="opts"><select class="qin" name="plang" style="max-width:260px">'
     '<option value="en">English</option><option value="ro">Română</option><option value="es">Español</option>'
     '<option value="de">Deutsch</option><option value="fr">Français</option><option value="tr">Türkçe</option></select></div></fieldset>'),
    q_input("name", "What's your first name?", "text", "So your plan can say hi to you.", ' autocomplete="given-name" maxlength="40" placeholder="First name"'),
    q_radio("sit", "How many hours do you sit on a normal day?", [("lt4", "Under 4"), ("4-8", "4 to 8"), ("8-12", "8 to 12"), ("12", "12 or more")]),
    q_radio("goal", "What do you want most right now?", [("mob", "Move without stiffness"), ("str", "Get stronger"), ("fat", "Lose some fat and get fitter"), ("desk", "Feel better at my desk (neck, back, posture)")]),
    q_radio("focus", "Which part do you want to work on most?", [("whole", "Whole body"), ("lower", "Legs and glutes"), ("upper", "Upper body and back"), ("core", "Core and posture")]),
    q_radio("exp", "How much do you train at the moment?", [("new", "I'm new to training"), ("some", "I trained before, not now"), ("reg", "2 or more times a week")]),
    q_radio("lvl", "What level do you think you are?", [("beg", "Beginner: I'm still learning the moves"), ("mid", "Intermediate: I train regularly and know the basic lifts"), ("adv", "Advanced: 2+ years of steady training, I train hard")]),
    q_radio("place", "Where will you train?", [("home", "At home"), ("gym", "At the gym"), ("both", "Both")]),
    q_check("equip", "What do you have at home?", [("bands", "Resistance bands"), ("db", "Dumbbells"), ("kb", "Kettlebell"), ("bar", "Pull-up bar"), ("all", "All of these")], "Optional: pick any, or none.", ' id="q-equip" hidden'),
    q_radio("time", "How much time per session?", [("10", "10 minutes"), ("20", "20 minutes"), ("35", "30 to 40 minutes"), ("auto", "Choose for me")]),
    q_radio("days", "How many days a week?", [("2", "2 days"), ("3", "3 days"), ("4", "4 days")]),
    q_radio("ache", "Do you have pain or stiffness anywhere right now?", [("no", "No"), ("yes", "Yes")], "", ' id="q-ache" hidden'),
    q_check("area", "Where do you feel it?", [("neck", "Neck"), ("upper", "Shoulders and upper back"), ("lower", "Lower back"), ("hips", "Hips"), ("wrists", "Wrists and elbows"), ("knees", "Knees")], "Pick all that apply.", ' id="q-area" hidden'),
    q_radio("feel", "How does it feel?", [("stiff", "Stiff or tight, and better once I move"), ("pain", "Pain: sharp, constant, wakes me up, numbness or tingling, or after an injury")], "", ' id="q-feel" hidden'),
    q_input("age", "How old are you?", "number", "", ' inputmode="numeric" min="10" max="100" placeholder="Age" style="max-width:140px"'),
    ('<fieldset class="qf"><legend><span class="qn"></span>Your height and weight (optional)</legend>'
     '<p class="small muted">Only used to give you a protein guide. No BMI, no goal weight. It stays on your phone and is not sent anywhere.</p>'
     '<div class="opts"><label class="small" style="display:flex;align-items:center;gap:10px">Height <input class="qin" type="number" name="height" inputmode="numeric" min="120" max="230" placeholder="165" style="max-width:120px"> cm</label>'
     '<label class="small" style="display:flex;align-items:center;gap:10px">Weight <input class="qin" type="number" name="weight" inputmode="decimal" min="30" max="250" step="0.5" placeholder="60" style="max-width:120px"> kg</label></div></fieldset>'),
    q_check("health", "Does any of this apply to you?", [
        ("heart", "Heart condition, chest pain or fainting when active"), ("surg6", "Surgery in the last 6 months"),
        ("preg", "Pregnant"), ("doc", "A doctor told me to limit exercise"),
        ("surg", "Older surgery or joint replacement (more than 6 months ago)"), ("spine", "Disc problem or a diagnosed back condition"),
        ("bp", "High blood pressure"), ("diab", "Diabetes"), ("asthma", "Asthma"), ("osteo", "Osteoporosis or low bone density"),
        ("hernia", "Hernia"), ("post", "I had a baby in the last 12 months"), ("none", "None of these")],
        "Pick all that apply. Your answers stay on your phone or computer and are not sent anywhere."),
    q_input("note", "Anything else you want me to know? (optional)", "textarea", "For example an exercise you love or hate, or your schedule. It stays on your phone. Please don't write medical details here."),
])

training = """
<section class="wrap page-head">
  <div class="split">
    <div>
      <p class="kicker">Online training</p>
      <h1>Your <em>custom</em> program, built around how much you sit.</h1>
      <p class="lead">Your goal, your stiff spots, your time, home or gym. Answer a few quick questions and your program is built from your answers: stronger, leaner, less stiff, or all three.</p>
      <div class="actions"><a class="btn" href="#quiz">Build my program</a></div>
    </div>
    <div class="portrait"><img src="assets/training-lunge.jpg" alt="Kristine doing a lunge with dumbbells in the gym" width="900" height="1125"></div>
  </div>
</section>

<section class="wrap block pt-s" aria-labelledby="how-title">
  <div class="block-head"><p class="kicker">How it works</p><h2 id="how-title">Three steps</h2></div>
  <ol class="steps">
    <li><b>Take the quiz.</b> Two minutes. Your answers stay in your browser.</li>
    <li><b>Get your custom program.</b> Your week, day by day, plus short resets for the spots that feel stiff.</li>
    <li><b>Train with me.</b> Follow-along videos filmed in the gym, with home versions, 10 to 40 minutes. Level Up members get their program, every video and a new workout every week.</li>
  </ol>
</section>

""" + lu_showcase("training") + """
<section class="wrap block" id="quiz" aria-labelledby="quiz-title">
  <div class="block-head"><p class="kicker">The quiz</p><h2 id="quiz-title">Build your program</h2></div>
  <p class="small muted notranslate" translate="no">The quiz stays in English, even if you translate the page, so the safety notes stay exact. A Romanian version is coming.</p>
  <form class="quiz notranslate" id="quiz-form" translate="no" novalidate>
    """ + QUIZ + """
    <p class="small muted" id="quiz-err" role="alert" hidden>Please answer every question (equipment and the last note are optional; for the health one, pick “None of these” if nothing applies).</p>
    <button class="btn" type="submit">Show my custom program</button>
  </form>
</section>

<section class="wrap block pt-s notranslate" id="result" translate="no" aria-live="polite" hidden>
  <article class="panel p-mint plan">
    <span class="tag">Your custom program</span>
    <p class="lead" id="r-hi"></p>
    <h2 id="r-track">Track</h2>
    <p class="muted" id="r-level"></p>
    <div id="r-age" class="notice-safe" hidden><b>This program is for adults.</b> If you are under 18, show this page to a parent, a PE teacher or a coach and train with them. The gentle mobility below is a safe place to start.</div>
    <div id="r-safe" class="notice-safe" hidden><b>Check with your doctor first.</b> Because of your health answers, start only with gentle mobility and ask your doctor before you add strength or cardio.</div>
    <div id="r-adj-w" class="notice-safe" hidden><b>Adjusted for you.</b> Show this plan to your doctor or physio before you start.<ul id="r-adj"></ul></div>
    <div id="r-pain" class="notice-safe" hidden><b>About the pain you mentioned.</b> Sharp, constant or night pain, numbness, tingling or pain after an injury should be checked by a doctor or physiotherapist. Until you have the all-clear, skip any exercise that hurts there; the resets for those spots stay out of your plan.</div>
    <h3>Your week</h3>
    <ul id="r-week"></ul>
    <div id="r-start-w" hidden><h3>How to start</h3><p id="r-start"></p></div>
    <div id="r-extra-w" hidden><h3>Every day</h3><ul id="r-extra"></ul></div>
    <h3 id="r-resets-h">Extra 5-minute resets</h3>
    <ul id="r-resets"></ul>
    <h3>On sitting days</h3>
    <p id="r-breaks"></p>
    <p class="small muted">General exercise and education, not medical or diet advice. Stop if anything feels sharp or painful.</p>
    @@JOIN@@
    <div class="row-btns" style="margin-top:14px">
      <a class="btn alt" href="{PAYHIP}">Start today: free 5-minute desk stretch</a>
    </div>
    <p class="small"><a href="shop.html#coaching">Want me to check your form? 1:1 coaching waitlist</a> · <button class="link-btn" id="q-again" type="button">Take the quiz again</button></p>
  </article>
</section>

<section class="wrap block" aria-labelledby="club-title">
  <div class="block-head"><p class="kicker">Now open</p><h2 id="club-title">What makes it custom</h2></div>
  <ul class="steps">
    <li><b>Your goal:</b> no stiffness, stronger, leaner, or feeling better at your desk.</li>
    <li><b>Your focus:</b> whole body, legs and glutes, upper body and back, or core and posture.</li>
    <li><b>Your place:</b> home, gym or both, with the equipment you actually have.</li>
    <li><b>Your time:</b> 10 to 40 minutes, 2 to 4 days a week.</li>
    <li><b>Your body:</b> resets for the spots that feel stiff, and a safer plan if something hurts.</li>
    <li><b>Your health:</b> age, past surgeries and conditions decide what goes in your plan and what stays out.</li>
  </ul>
  <p class="small muted mt-s">Your program is built from these building blocks:</p>
  <div class="tracks">
    <article class="panel p-blue"><h3>Unstiff</h3><p class="muted">Mobility for people who sit all day. 10 to 20 minutes, anywhere.</p></article>
    <article class="panel p-pink"><h3>Get Strong</h3><p class="muted">Strength at home or at the gym, with a focus on legs and glutes, upper body or core. Beginner and intermediate.</p></article>
    <article class="panel p-lilac"><h3>Shape Up</h3><p class="muted">Strength plus short cardio sessions (jump rope, incline walking) and simple daily habits. No crash diets.</p></article>
    <article class="panel p-mint"><h3>Desk Reset</h3><p class="muted">Posture, neck and back: upper-back strength, core and 5-minute resets for the spots that complain.</p></article>
  </div>
  <p class="small muted mt-s">Every program runs in 4-week blocks that get a little harder each week, with gym and home versions. A new workout every week and a monthly live class with me. Want me to check your form and adjust it by hand? That's <a href="shop.html#coaching">1:1 coaching</a>. Founding price for people on the waitlist.</p>
</section>

<section class="wrap block" id="library" aria-labelledby="lib-title">
  <div class="block-head"><p class="kicker">Inside the program</p><h2 id="lib-title">The exercise library, filmed in the gym</h2>
  </div>
""" + library_html() + """
</section>

<section class="wrap block" aria-labelledby="coachme-title">
  <div class="block-head"><p class="kicker">Who builds your program</p><h2 id="coachme-title">Built by a coach who sits all day too</h2></div>
  <div class="split">
    <div class="portrait"><img src="assets/kristine-window.jpg" alt="Kristine Maia in the gym, looking out of the window" width="900" height="1125" loading="lazy"></div>
    <div class="prose">
      <p class="lead">I'm Kristine. I stream for hours, so I know exactly how a long day in a chair feels.</p>
      <ul class="creds">
        <li>Studied Physical Education and Sport</li>
        <li>I've written personalized training plans and run online workout challenges</li>
        <li>5 years live on Twitch, with a stretch break every hour for a community of 72,000</li>
      </ul>
      <p class="muted">Every exercise in your program is filmed by me, in the gym, with a home version.</p>
    </div>
  </div>
""" + testimonials_html() + """
</section>

<section class="wrap block pt-s" aria-labelledby="tfaq-title">
  <div class="block-head"><p class="kicker">Questions</p><h2 id="tfaq-title">Before you start</h2></div>
  <div class="faq">
    <details><summary>Is this medical treatment?</summary><p>No. I studied Physical Education and Sport and coach mobility and strength. This is general exercise and education. If you have pain, an injury or a medical condition, see a doctor first.</p></details>
    <details><summary>Will this help me lose weight?</summary><p>The Shape Up track combines strength, short cardio and daily movement, which supports fat loss together with how you eat. I don't promise kilos or write diets. For personal nutrition, talk to a dietitian.</p></details>
    <details><summary>I'm a complete beginner. Is it for me?</summary><p>Yes. The beginner plans start with short sessions and simple moves, and every exercise has an easier option.</p></details>
    <details><summary>Home or gym?</summary><p>Both work. Every workout has a gym version and a home version, and you can mix them in the same week.</p></details>
    <details><summary>Do you make meal plans?</summary><p>No. I'm not a dietitian, so I don't write personal meal plans. I share general food ideas and quick recipes.</p></details>
  </div>
</section>

<script>
(function(){
  var f=document.getElementById('quiz-form'); if(!f) return;
  var res=document.getElementById('result'), err=document.getElementById('quiz-err');
  var qEquip=document.getElementById('q-equip'), qFeel=document.getElementById('q-feel'), qAche=document.getElementById('q-ache'), qArea=document.getElementById('q-area');
  var AREAS={neck:'Neck reset',upper:'Shoulders and upper back reset',lower:'Lower back reset',hips:'Hips reset',wrists:'Wrists and elbows reset',knees:'Knee-friendly hips and ankles'};
  var BREAKS={'lt4':'One 2-minute stretch break in the middle of the day.','4-8':'A 2-minute stretch break every 2 hours.','8-12':'A 2-minute stretch break every 90 minutes. Set a timer.','12':'A 2-minute stretch break every hour, like we do on stream. Set a timer.'};
  var SPLIT={
    whole:{2:['Full body A','Full body B'],3:['Lower body and core','Upper body and back','Full body'],4:['Lower body','Upper body and back','Lower body','Upper body and core']},
    lower:{2:['Legs and glutes','Full body'],3:['Legs and glutes','Upper body and back','Glutes and core'],4:['Legs','Upper body and back','Glutes and hamstrings','Upper body and core']},
    upper:{2:['Upper body and back','Full body'],3:['Upper body and back','Lower body and core','Shoulders and posture'],4:['Upper body and back','Lower body','Shoulders and posture','Lower body and core']},
    core:{2:['Full body + core finisher','Full body + core finisher'],3:['Lower body + core','Upper body and posture','Core and full body'],4:['Lower body + core','Upper body and posture','Lower body + core','Core and full body']}
  };
  var ADJ={
    surg:'Older surgery: follow the limits your surgeon or physio gave you, and skip moves that load that area until they say it is fine.',
    spine:'Back condition: no heavy bending or twisting under load; a physio should check which moves are right for you.',
    bp:'High blood pressure: breathe out on the effort, never hold your breath, no max lifts, and get up slowly from the floor.',
    diab:'Diabetes: keep water and a quick snack nearby, and ask your doctor how training fits with your treatment.',
    asthma:'Asthma: keep your inhaler nearby, warm up a few extra minutes and build cardio up slowly.',
    osteo:'Low bone density: no jumping and no loaded rounding of the spine (like weighted sit-ups); strength work built up slowly.',
    hernia:'Hernia: no heavy straining or breath-holding, gentle core work only, and check with your doctor first.',
    post:'After a baby: start with breathing and pelvic-floor work; no jumping or crunches until a doctor or pelvic-floor physio clears you.'
  };
  function val(n){var e=f.querySelector('input[name="'+n+'"]:checked');return e?e.value:null}
  function vals(n){return [].map.call(f.querySelectorAll('input[name="'+n+'"]:checked'),function(x){return x.value})}
  function li(t){var l=document.createElement('li');l.textContent=t;return l}
  f.addEventListener('change',function(e){
    var t=e.target, solo={health:'none',equip:'all'}[t.name]; if(!solo||!t.checked) return;
    [].forEach.call(f.querySelectorAll('input[name="'+t.name+'"]'),function(x){ if(t.value===solo?x.value!==solo:x.value===solo) x.checked=false; });
  });
  function clear(n){[].forEach.call(f.querySelectorAll('input[name="'+n+'"]'),function(x){x.checked=false})}
  function sync(){
    var pl=val('place'); qEquip.hidden=!(pl==='home'||pl==='both');
    // Unde doare: direct la mobilitate/birou; la slăbit/forță doar dacă spune că are dureri sau înțepeneală.
    var g=val('goal'), body=(g==='mob'||g==='desk');
    qAche.hidden=body||!g; if(qAche.hidden) clear('ache');
    qArea.hidden=!(body||val('ache')==='yes'); if(qArea.hidden) clear('area');
    qFeel.hidden=vals('area').length===0; if(qFeel.hidden) clear('feel');
    var k=0;[].forEach.call(f.querySelectorAll('fieldset.qf'),function(fs){var q=fs.querySelector('.qn'); if(!fs.hidden){k++; q.textContent=k+'. ';}});
  }
  (function(){var ps=f.querySelector('select[name="plang"]'),bl=((navigator.language||'en').slice(0,2)).toLowerCase();if(ps&&['ro','es','de','fr','tr'].indexOf(bl)>-1)ps.value=bl})();
  f.addEventListener('change',sync);
  f.addEventListener('submit',function(e){
    e.preventDefault();
    var need=['sit','goal','focus','exp','lvl','place','time','days','health']; if(!qAche.hidden) need.push('ache'); if(!qFeel.hidden) need.push('feel');
    var nameEl=f.querySelector('input[name="name"]'), ageEl=f.querySelector('input[name="age"]');
    var nm=nameEl.value.trim(), ageN=parseInt(ageEl.value,10);
    if(!nm){ err.hidden=false; nameEl.closest('fieldset').scrollIntoView({behavior:'smooth',block:'center'}); nameEl.focus(); return; }
    for(var i=0;i<need.length;i++){ if(!val(need[i])){ err.hidden=false; var q=f.querySelector('input[name="'+need[i]+'"]'); q.closest('fieldset').scrollIntoView({behavior:'smooth',block:'center'}); return; } }
    if(!(ageN>=10&&ageN<=100)){ err.hidden=false; ageEl.closest('fieldset').scrollIntoView({behavior:'smooth',block:'center'}); ageEl.focus(); return; }
    err.hidden=true;
    var a={sit:val('sit'),goal:val('goal'),focus:val('focus'),exp:val('exp'),place:val('place'),time:val('time'),days:+val('days'),age:(ageN<18?'u18':ageN<40?'18':ageN<60?'40':'60'),feel:val('feel'),lvl:val('lvl')};
    var eq=vals('equip'), areas=vals('area'), hl=vals('health'), pain=(a.feel==='pain'&&areas.length>0);
    var has=function(x){return hl.indexOf(x)>-1}, minor=(a.age==='u18');
    var safe=minor||['heart','surg6','preg','doc'].some(has);
    var adj=Object.keys(ADJ).filter(has).map(function(x){return ADJ[x]});
    if(a.age==='60') adj.push('60 or more: two minutes of balance practice next to a wall on training days.');
    var noJump=['osteo','post','hernia'].some(has)||areas.indexOf('knees')>-1;
    var auto=(a.time==='auto');
    if(auto) a.time=(a.exp==='reg'&&(a.goal==='str'||a.goal==='fat'))?'35':'20';
    var mins={'10':'10','20':'20','35':'30 to 40'}[a.time];
    // Nivelul: cel ales de om; cine e nou la antrenament începe oricum ca Beginner; cine a făcut pauză primește „returning”.
    var lv=(a.exp==='new')?'beg':a.lvl;
    var level={beg:'Beginner',mid:'Intermediate',adv:'Advanced'}[lv]+((a.exp==='some')?' (returning)':'');
    var START={
      beg:'Weeks 1 and 2 are learning weeks: very light weights, 2 sets, and stop every set with 4 or 5 reps still in the tank. Good starting points: 2 to 4 kg dumbbells for shoulders and arms, 4 to 8 kg for goblet squats and rows, 10 to 20 kg on the lat pulldown, and hip thrusts with no weight first. Write down every set and go up 1 to 2 kg only when every rep looks clean.',
      mid:'3 sets, stopping with about 2 reps in the tank. Pick weights you can lift 8 to 12 times. When you hit 12 on every set, go up 1 to 2 kg and start again at 8. Write down every set.',
      adv:'3 to 4 sets with harder versions of the moves, stopping 1 or 2 reps before failure. Write down every set and add weight or reps each week. Want me to program and check your lifts by hand? That is what 1:1 coaching is for.'};
    var noWeights=(a.place==='home')&&!eq.some(function(x){return x==='db'||x==='kb'||x==='all'});
    var startTxt=noWeights
      ?'You train with your body weight. Start with the easier version of each move and slow reps'+(lv==='beg'?', 2 sets in weeks 1 and 2':'')+'. When every rep of every set looks clean, move to the harder version or add reps. Write down what you did each time.'
      :START[lv];
    if(a.exp==='new'&&a.lvl!=='beg') startTxt='You are new to training, so we start at Beginner and build up fast. '+startTxt;
    if(a.exp==='some'&&lv!=='beg') startTxt+=' You have trained before, so keep weeks 1 and 2 lighter than you think, then build up.';
    var homeKit=eq.indexOf('all')>-1?'home, with bands, dumbbells, a kettlebell and a pull-up bar':eq.length?('home, with '+eq.map(function(x){return {bands:'bands',db:'dumbbells',kb:'a kettlebell',bar:'a pull-up bar'}[x]}).join(', ')):'home, no equipment';
    var where={home:homeKit,gym:'gym',both:'gym and '+homeKit}[a.place];
    var dayPlace=function(i){ if(a.place!=='both') return ''; return (i%2===0)?' (gym)':' (home)'; };
    var track, week=[], extra=[];
    if(safe){
      track='Unstiff (gentle)'; level='Beginner';
      for(var j=1;j<=a.days;j++) week.push('Day '+j+': gentle mobility, '+(a.time==='35'?'20':mins)+' minutes');
    } else if(a.goal==='mob'){
      track='Unstiff';
      for(var j=1;j<=a.days;j++) week.push('Day '+j+': Unstiff, full-body mobility, '+mins+' minutes');
    } else if(a.goal==='desk'){
      track='Desk Reset';
      var dr=['Upper back and core strength','Unstiff: neck, shoulders and hips','Upper back, glutes and core','Unstiff: full body'];
      for(var j=0;j<a.days;j++) week.push('Day '+(j+1)+': '+dr[j]+dayPlace(j)+', '+mins+' minutes');
      extra.push('A 5-minute reset at your desk, once a day');
    } else {
      var express=(a.time==='10');
      var s=(a.goal==='fat')?Math.max(2,a.days-1):a.days;
      var plan=SPLIT[a.focus][s];
      track=(a.goal==='fat'?'Shape Up':'Get Strong')+(express?' · Express':'');
      plan.forEach(function(p,i){ week.push('Day '+(i+1)+': '+p+dayPlace(i)+', '+mins+' minutes'); });
      if(a.goal==='fat'){
        week.push('Day '+(s+1)+': Cardio, 15 to 20 minutes ('+(noJump?'incline walking or marching in place, no jumping':'jump rope intervals or incline walking')+')'+(a.place==='both'?' (home or gym)':''));
        extra.push('Walk a bit more than you do now, for example 2,000 extra steps a day');
        extra.push('Protein and vegetables at each meal; hand portions instead of a scale (general food ideas, not a diet)');
      }
    }
    // salvează planul pe telefon, ca my-program.html să-l deschidă direct după cumpărare (nu se trimite nicăieri)
    try{localStorage.setItem('kmp:quiz',JSON.stringify({lang:(f.querySelector('select[name="plang"]')||{}).value||'en',name:nm,goal:(safe?'mob':a.goal),focus:a.focus,place:a.place,days:a.days,time:a.time,lvl:(safe?'beg':lv),jump:(noJump?'no':'yes'),ts:Date.now()}))}catch(e){}
    var shownAreas=pain?[]:areas;
    var hN=parseFloat((f.querySelector('input[name="height"]')||{}).value), wN=parseFloat((f.querySelector('input[name="weight"]')||{}).value);
    var hOk=(hN>=120&&hN<=230), wOk=(wN>=30&&wN<=250);
    if(wOk&&!safe&&!minor){ extra.push('Protein: a general guide for people who train is about 1.4 to 2 g per kg of body weight a day. For you that is roughly '+Math.round(wN*1.4/5)*5+' to '+Math.round(wN*2/5)*5+' g, spread over your meals (general information, not a diet).'); }
    document.getElementById('r-hi').textContent='Hi '+nm+', here is your plan.';
    document.getElementById('r-track').textContent=track;
    var showStart=!safe&&a.goal!=='mob';
    document.getElementById('r-start').textContent=startTxt;
    document.getElementById('r-start-w').hidden=!showStart;
    var note=f.querySelector('textarea[name="note"]').value.trim();
    var wf=document.getElementById('r-wl');
    if(wf){ var setv=function(n,v){var x=wf.querySelector('input[name="'+n+'"]'); if(x) x.value=v;};
      setv('plan',track); setv('level',level); setv('where',where); setv('days',a.days+' a week'); setv('note',note);
      var wn=wf.querySelector('input[name="name"]'); if(wn&&!wn.value) wn.value=nm; }
    document.getElementById('r-level').textContent='Level: '+level+' · '+where+(safe?'':' · '+a.days+' days a week · '+mins+' minutes'+(auto?' (chosen for you)':''));
    document.getElementById('r-age').hidden=!minor;
    document.getElementById('r-safe').hidden=!safe||minor;
    var aj=document.getElementById('r-adj');aj.innerHTML='';adj.forEach(function(t){aj.appendChild(li(t))});
    document.getElementById('r-adj-w').hidden=safe||!adj.length;
    document.getElementById('r-pain').hidden=!pain;
    var w=document.getElementById('r-week');w.innerHTML='';week.forEach(function(t){w.appendChild(li(t))});
    var ex=document.getElementById('r-extra');ex.innerHTML='';extra.forEach(function(t){ex.appendChild(li(t))});
    document.getElementById('r-extra-w').hidden=!extra.length;
    var r=document.getElementById('r-resets');r.innerHTML='';
    if(shownAreas.length){shownAreas.forEach(function(x){r.appendChild(li(AREAS[x]+', 5 minutes, on any day'))})}
    else r.appendChild(li(pain?'Resets for those spots come after your doctor or physio says it is okay.':'No extra resets needed. Keep the stretch breaks.'));
    document.getElementById('r-breaks').textContent=BREAKS[a.sit];
    res.hidden=false; res.scrollIntoView({behavior:'smooth',block:'start'});
  });
  document.getElementById('q-again').addEventListener('click',function(){f.reset();sync();res.hidden=true;document.getElementById('quiz').scrollIntoView({behavior:'smooth'})});
  sync();
})();
</script>
""" + free_band("Start with <em>five</em> minutes.", LIST_PERKS)
page(
    "training.html",
    "Online Training · Kristine Maia",
    "Take the 2-minute quiz and get your custom program, built around how much you sit: stronger, leaner or less stiff, at home, at the gym or both.",
    training,
)


# =====================================================================
# 2b. GHIDURI DE FORMĂ (guides.html): reel-urile cu greșeli, explicate pe larg
#     Un ghid nou = încă un element în GUIDES (video din assets/video + texte).
# =====================================================================
GUIDES = [
    {"id": "squat", "video": "ghid-squat", "kicker": "Legs · squat", "title": "3 squat mistakes I see every leg day",
     "intro": "If you sit all day, your hips and ankles get stiff, and the squat is where it shows. Here are the three mistakes I see most, and the one cue that fixes each.",
     "fixes": [("Knees cave in", "Push your knees out so they follow your toes, all the way down and all the way up."),
               ("Chest drops", "Keep your chest up and your eyes forward. Holding a dumbbell at your chest (goblet squat) makes this easier."),
               ("Heels lift", "Keep your whole foot down and your weight over the middle of your foot. If your heels still lift, squat to a bench and work on your ankles.")],
     "try": "Film one set from the side with a light weight. Check one mistake at a time.",
     "who": "Beginners and anyone who sits for long hours. Skip it if your knees or hips hurt (not just feel stiff) and see a physio first."},
    {"id": "cable-row", "video": "ghid-cable-row", "kicker": "Back · seated cable row", "title": "3 cable row mistakes I see in every gym",
     "intro": "The seated row is one of the best moves against the desk hunch, if you do it right. These three mistakes move the work away from your upper back.",
     "fixes": [("Shoulders rounded", "Sit tall and set your shoulders back and down before every pull."),
               ("Leaning back", "Keep your torso still. If you have to swing to move the weight, it is too heavy."),
               ("Elbows out", "Keep your elbows close to your sides and pull the handle to your belly button.")],
     "try": "Use a light weight for the first set and pause for one second with the handle at your belly.",
     "who": "Anyone who sits a lot and wants a stronger upper back. If you have shoulder or back pain, check with a doctor or physio first."},
    {"id": "hang", "video": "ghid-hang", "kicker": "Shoulders · hang", "title": "Shoulders stiff from the mouse? Hang for 20 seconds",
     "intro": "Hanging from a bar lets your shoulders and upper back get long after hours with your arms in front of you. It also trains your grip.",
     "fixes": [("Grip", "Hands about shoulder width, a full grip around the bar."),
               ("Feet off, arms long", "Let your body hang and breathe slowly. Start with 10 seconds and build up to 20."),
               ("Can't hold it yet?", "Keep your toes on the step or a box and take some of your weight. Step down, don't drop.")],
     "try": "Two or three hangs of 10 to 20 seconds at the end of a session, or between sets.",
     "who": "Most people who sit all day. Skip it if you have a shoulder injury, shoulder pain or recent surgery, and ask your doctor first."},
]

def guide_html(g):
    fx = "".join('<li><b>%s.</b> %s</li>' % (a, b) for a, b in g["fixes"])
    return ('<article class="guide" id="%(id)s">' % g + '<div class="guide-v">' + vclip(g["video"], g["title"], "vcard big") + '</div>'
            '<div class="guide-t"><p class="kicker">%(kicker)s</p><h2>%(title)s</h2><p class="lead">%(intro)s</p>' % g +
            '<h3>What to fix</h3><ol class="steps">%s</ol>' % fx +
            '<h3>Try this</h3><p class="muted">%(try)s</p><h3>Who it is for</h3><p class="muted">%(who)s</p>' % g +
            '<div class="row-btns"><button class="btn" type="button" data-open-chat>Send me your video</button>'
            '<a class="btn alt" href="training.html#quiz">Build my program</a></div></div></article>')

guides = """
<section class="wrap page-head">
  <p class="kicker">Form guides</p>
  <h1>Move <em>better</em>, one mistake at a time.</h1>
  <p class="lead">Short videos of the mistakes I see most in the gym, with the cue that fixes each one. Filmed by me, for people who sit all day.</p>
  <nav class="chips" aria-label="Guides">""" + "".join('<a href="#%s">%s</a>' % (g["id"], g["kicker"]) for g in GUIDES) + """</nav>
</section>

<section class="wrap block pt-0 guides">
""" + "".join(guide_html(g) for g in GUIDES) + """
  <p class="small muted">General exercise information, not medical advice. Stop if anything feels sharp or painful.</p>
</section>
""" + free_band("Start with <em>five</em> minutes.", LIST_PERKS)
page(
    "guides.html",
    "Form Guides · Kristine Maia",
    "Short videos of the most common gym mistakes (squat, cable row, hang) and the cue that fixes each one. For people who sit all day.",
    guides,
)


# =====================================================================
# 3. SHOP (shop.html)
#    „Tell me when it's out” / „Join the waitlist” duc la formularul de email (#free).
#    Când e-book-ul și programul sunt pe Payhip, pui linkul Payhip în locul lui #free.
# =====================================================================
shop = """
<section class="wrap page-head">
  <p class="kicker">Shop</p>
  <h1>When a minute isn't <em>enough</em>.</h1>
  <p class="lead">Everything here is built for people who sit for long hours. Start small. You can always go further.</p>
</section>

""" + lu_showcase("shop") + """

<section class="wrap block" aria-labelledby="coach-title">
  <div class="block-head"><p class="kicker">Coming soon · small group</p><h2 id="coach-title">Train with me, one to one</h2></div>
  <article class="panel p-mint" id="coaching">
    <span class="tag">Waitlist · 10 spots</span>
    <h3>1:1 coaching: training and nutrition</h3>
    <p class="p">€149<small>per month · founding clients €119, 3-month start</small></p>
    <p class="muted">Your training and your eating, built around your week and checked by me every week. Made for people who sit for long hours and want to get stronger, leaner and move better.</p>
    <ul><li>A training plan for your goal, your schedule and your equipment, adjusted every week</li><li>Form checks: send me short videos of your sets and I tell you what to change</li><li>Nutrition coaching: your calorie and protein targets, hand portions, food ideas that fit your week and a weekly check-in on your habits</li><li>Messages with me Monday to Friday, plus the Custom Program included</li></ul>
    <p class="small muted">For healthy adults. Not included: diets for medical conditions, pregnancy or eating disorders, or medical advice; for those, see a doctor or a registered dietitian.</p>
    @@COACH_FORM@@
    <p class="small muted">People on the waitlist hear first and get founding-client pricing.</p>
  </article>
</section>

<section class="wrap block" id="gear" aria-labelledby="gear-title">
  <div class="block-head"><p class="kicker">Gear I actually use</p><h2 id="gear-title">Discount codes</h2><p class="small muted">Affiliate links: I may earn a small commission at no extra cost to you. I only list things I use myself.</p></div>
  <div class="codes">
    <article class="ticket"><p class="off">10% off</p><h3>Dope Rope</h3><p class="muted">The jump rope I use for my 5-minute warm-up before every gym session.</p><p class="code">Code <b>KRISTINEMAIA</b></p><a class="tl" href="https://tr.ee/5f-lNcZRS3" rel="sponsored noopener" target="_blank">Shop Dope Rope</a></article>
    <article class="ticket"><p class="off">20% off</p><h3>Revo Natural</h3><p class="muted">Recovery creams I use after long streams and training.</p><p class="code">Code <b>KRISTINE20</b></p><a class="tl" href="https://revonatural.ro/" rel="sponsored noopener" target="_blank">Shop Revo Natural</a></article>
    <article class="ticket"><p class="off">15% off</p><h3>Bewit</h3><p class="muted">Natural products that are part of my daily routine.</p><p class="code">Code <b>KRISTINE15</b></p><a class="tl" href="https://tr.ee/ZLILudyoJa" rel="sponsored noopener" target="_blank">Shop Bewit</a></article>
  </div>
</section>

<section class="wrap block pt-s" aria-labelledby="faq-title">
  <div class="block-head"><p class="kicker">Questions</p><h2 id="faq-title">Before you buy</h2></div>
  <div class="faq">
    <details><summary>Is this medical treatment?</summary><p>No. I studied Physical Education and Sport and coach mobility. Everything here is general exercise and education, not a diagnosis or treatment. If you have pain or an injury, see a doctor.</p></details>
    <details><summary>How does 1:1 coaching work?</summary><p>You tell me your goal, your schedule, your equipment and how you eat now. I build your training plan and your calorie and protein targets, you train and send me short videos of your sets, and every week we check in on your training and your habits and I adjust both. It is coaching, not treatment.</p></details>
    <details><summary>Do you help with food?</summary><p>In 1:1 coaching, yes: calorie and protein targets, hand portions and food ideas that fit your week, for healthy adults. I'm not a dietitian, so I don't plan diets for medical conditions, pregnancy or eating disorders.</p></details>
    <details><summary>Do I need equipment?</summary><p>A chair, a wall and a bit of floor space. Some routines use a resistance band, which is optional.</p></details>
    <details><summary>How do I get my product after paying?</summary><p>You get an email with your download or access link right after payment.</p></details>
    <details><summary>Refunds</summary><p>See the purchase terms on the <a href="legal.html">legal page</a>.</p></details>
  </div>
</section>
""" + free_band("Start with <em>five</em> minutes.", LIST_PERKS)
page(
    "shop.html",
    "Shop · Kristine Maia",
    "Level Up, my training program (7 days free, then $15/month), and 1:1 coaching with training and nutrition (waitlist), plus discount codes for gear I use.",
    shop,
)


# =====================================================================
# 4. LIVE (live.html)
# =====================================================================
live = """
<section class="wrap page-head">
  <p class="kicker">Live on Twitch</p>
  <h1>Come for the stream. Stay for the <em>stretch</em>.</h1>
  <p class="lead">Five years live and 72K followers. The streams are relaxed, the chat is kind, and when I game we stand up for two minutes every hour.</p>
  <div class="actions"><a class="btn" href="{TWITCH}">Watch on Twitch</a><a class="tl" href="{TWITCH}/schedule">See the schedule</a></div>
</section>

<section class="wrap pb-m" aria-labelledby="week-title">
  <h2 id="week-title">What's on stream.</h2>
  <p class="lead mt-s">My streams change from day to day. You might find a workout, a mobility session, yoga, cooking, gaming, just chatting, or simply good vibes. Bring a chair, a wall or a mat if you want to move with me.</p>
  <ul class="topics lg" aria-label="What happens on stream">
    <li>Workouts</li><li>Mobility</li><li>Yoga</li><li>Cooking</li><li>Gaming</li><li>Just chatting</li><li>Good vibes</li>
  </ul>
  <p class="small muted mt-s">Streams are announced on my <a href="{TWITCH}/schedule">Twitch schedule</a>.</p>
</section>

<section class="wrap block pt-s">
  <div class="duo">
    <div class="panel p-lilac">
      <p class="kicker">Support the stream</p>
      <h2>Subscribing keeps it going</h2>
      <p>Every sub supports the channel directly and helps me make more mobility and cooking streams. Thank you.</p>
      <a class="btn" href="{TWITCH}">Subscribe on Twitch</a>
    </div>
    <div class="panel plain">
      <p class="kicker">Chat rules</p>
      <h2>Kind, curious, on topic</h2>
      <ul class="muted">
        <li>Be kind to each other and to me.</li>
        <li>No sexual comments. Instant ban.</li>
        <li>No personal questions about my private life.</li>
        <li>Health questions are welcome, but I can't diagnose anyone. Not medical advice.</li>
      </ul>
    </div>
  </div>
</section>
"""
page(
    "live.html",
    "Live on Twitch · Kristine Maia",
    "Live on Twitch: workouts, mobility, yoga, cooking, gaming and just chatting, with a 2-minute stretch break every hour when I game.",
    live,
)


# =====================================================================
# 5. DESPRE (about.html)
# =====================================================================
about = """
<section class="wrap page-head">
  <p class="kicker">About</p>
  <h1>Hi, I'm <em>Kristine</em>.</h1>
</section>

<section class="wrap block pt-0">
  <div class="split">
    <div class="portrait"><img src="assets/kristine-about.jpg" alt="Kristine Maia in the gym" width="900" height="1125"></div>
    <div class="prose">
      <p class="lead">I help people who sit all day move better, recover faster and eat well, without making it complicated.</p>
      <p>I've streamed on Twitch for five years and built a community of 72,000 people around the world. I studied Physical Education and Sport at university, and I coach mobility and recovery for people who sit all day.</p>
      <p>On stream I train, cook, paint and play games. Over the years my chat kept telling me the same thing: stiff necks, sore wrists, tight hips, too much takeaway. So I started doing something about it live, two minutes at a time. That became the hourly stretch break when I game, and it's what everything on this site is built on.</p>
      <h2>What I am</h2>
      <ul class="creds">
        <li>Studied Physical Education and Sport</li>
        <li>Mobility &amp; recovery coach</li>
      </ul>
      <p class="muted">I'm not a medical professional, and nothing here is medical advice, a diagnosis or a treatment.</p>
      <div class="actions"><a class="btn" href="free.html">Try the free routines</a><a class="tl" href="{TWITCH}">Watch live on Twitch</a></div>
    </div>
  </div>
</section>
""" + free_band("Start with <em>five</em> minutes.", LIST_PERKS)
page(
    "about.html",
    "About Kristine Maia",
    "Studied Physical Education and Sport, mobility coach and Twitch Partner helping people who sit all day.",
    about,
)


# =====================================================================
# 6. BRANDURI (brands.html)
# =====================================================================
brands = """
<section class="wrap page-head">
  <p class="kicker">For brands</p>
  <h1>Reach people who <em>sit</em> all day.</h1>
  <p class="lead">My audience games, streams and works long hours at a desk, and they want to feel better doing it. I partner with brands that genuinely help with that.</p>
  <div class="actions"><a class="btn" href="mailto:{EMAIL}?subject=Partnership">Email me</a><span class="small muted">{EMAIL} · media kit on request</span></div>
</section>

<section class="wrap pb-s" aria-label="Numbers">
  <div class="stats">
    <div class="stat"><strong>72K</strong><span>Twitch followers · Partner</span></div>
    <div class="stat"><strong>125–230</strong><span>average live viewers per month (last 12 months)</span></div>
    <div class="stat"><strong>12.7K</strong><span>Instagram followers (@kristinemaia11)</span></div>
    <div class="stat"><strong>5 years</strong><span>streaming, 4–5 streams a week</span></div>
    <div class="stat"><strong>142K</strong><span>Instagram views in the last 30 days</span></div>
    <div class="stat"><strong>12.6K</strong><span>views on my jump-rope affiliate reel</span></div>
  </div>
</section>

<section class="wrap block">
  <div class="cols">
    <div><p class="kicker">Good fits</p><h2>What I promote</h2><ul><li>Ergonomics: desks, chairs, mice and keyboards</li><li>Recovery tools: massage guns, rollers, creams</li><li>Nutrition: quick meals, protein, healthy snacks</li><li>Sportswear, mats and training gear</li></ul><p class="small muted">I say no to anything that doesn't fit a health-focused audience.</p></div>
    <div><p class="kicker">Formats</p><h2>How we can work together</h2><ul><li>Sponsored segment inside a stream (a workout, a cooking stream or gaming)</li><li>Dedicated sponsored stream</li><li>Instagram reels package (2–4 reels)</li><li>Discount code for my community, tracked</li><li>Longer-term ambassador or advisory role</li></ul><p class="small muted">All sponsored content is clearly labelled.</p></div>
  </div>
  <div class="notice mt-m"><strong>Current partners:</strong> Dope Rope (jump ropes), Revo Natural (recovery creams) and Bewit (natural products), all with tracked discount codes for my community. Each one gets a short segment on stream and a reel.</div>
</section>
"""
page(
    "brands.html",
    "Partnerships · Kristine Maia",
    "Partner with Kristine Maia: Twitch Partner with 72K followers and a health-focused audience of people who sit all day.",
    brands,
)


# =====================================================================
# 8. LEGAL (legal.html) · de verificat cu avocatul / contabila
# =====================================================================
legal = """
<section class="wrap page-head">
  <p class="kicker">Legal</p>
  <h1>Legal &amp; <em>privacy</em></h1>
  <p class="notice">TODO: completează datele firmei și roagă avocatul sau contabila să verifice această pagină înainte de lansare.</p>
</section>

<section class="wrap block pt-0">
  <div class="prose">
    <h2>Who runs this site</h2>
    <p class="muted">[TODO: denumirea firmei], CUI [TODO], [TODO: sediul]. Contact: {EMAIL}.</p>
    <h2>Not medical advice</h2>
    <p class="muted">All content on this site, in my streams and in my products is general information about exercise, mobility and nutrition. It is not medical advice, diagnosis or treatment. I studied Physical Education and Sport and coach mobility, not a medical professional. If you have pain, an injury, a medical condition, are pregnant or take medication, talk to a doctor before starting any routine or changing your diet.</p>
    <h2>Privacy</h2>
    <p class="muted">If you join the email list, your email address is stored by my email provider [TODO: MailerLite / Kit] only to send you the free routine and updates. You can unsubscribe at any time with one click. If you buy something, your order is processed by [TODO: Payhip], which handles payment and delivery. This site does not use advertising cookies. Fonts are loaded from Google Fonts, so your browser sends your IP address to Google when a page loads. If you choose another language in the menu, the page text is sent to Google Translate to be translated; the quiz is never translated, so your answers (including your first name and age) stay on your device. If you join the coaching waitlist, the form sends your first name and email to me through my website host [Netlify Forms], only so I can email you when spots open. Your quiz answers (including health answers, age, height and weight) stay on your device and are never sent. If you join Level Up, Payhip handles the payment, your account and the receipts. If you start a live chat, your messages are handled by the chat provider [Tawk.to] only to answer you. To ask about, correct or delete your data, email {EMAIL}.</p>
    <h2>Purchases</h2>
    <p class="muted">Digital products are delivered by email right after payment. [TODO: politica de retur, verificată de avocat: de exemplu, dreptul de retragere pentru conținut digital și momentul în care se pierde].</p>
    <h2>Affiliate links</h2>
    <p class="muted">Some links on this site are affiliate links. If you buy through them I may earn a small commission at no extra cost to you. Sponsored content is always labelled.</p>
  </div>
</section>
"""
page("legal.html", "Legal & Privacy · Kristine Maia", "Legal information, privacy and medical disclaimer.", legal, cur="none")

thanks = """
<section class="wrap page-head">
  <p class="kicker">Waitlist</p>
  <h1>You're on the list 💗</h1>
  <p class="lead">Thank you! I'll email you as soon as it opens. In the meantime, start with the free 5-minute desk stretch.</p>
  <div class="actions"><a class="btn" href="{PAYHIP}">Get the free desk stretch</a> <a class="btn alt" href="index.html">Back to the home page</a></div>
</section>
"""
page("thanks.html", "Thank you · Kristine Maia", "You're on the waitlist.", thanks, cur="none")

with open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8") as f:
    f.write("User-agent: *\nAllow: /\nDisallow: /my-program.html\nDisallow: /log.html\nDisallow: /thanks.html\n\nSitemap: " + SITE + "sitemap.xml\n")
with open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + "".join("  <url><loc>%s</loc></url>\n" % (SITE + ("" if p == "index.html" else p)) for p in SITEMAP_PAGINI)
            + "</urlset>\n")
print("ok: 9 pages + robots.txt + sitemap.xml written to " + OUT)
