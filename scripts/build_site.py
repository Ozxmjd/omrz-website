#!/usr/bin/env python3
"""Builds the OnePlume marketing pages (NL in the root, EN in /en/).

Run:  python3 scripts/build_site.py
It overwrites only the marketing pages listed in PAGES. The customer pages
(login, aanmelden, dashboard, scan, abonnement, wachtwoord-reset, legal pages,
omrz-hq panels) are never touched.
"""
import os
from html import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://oneplume.nl"
FONTS = ("https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,400;12..96,600;12..96,700"
         "&family=Geist:wght@400;500;600&display=swap")

ARROW = ('<svg width="20" height="20" viewBox="0 0 20 20" aria-hidden="true"><path d="M5 10h10m-4-4 4 4-4 4" '
         'fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>')

# page key -> file name (same in both languages)
FILES = {"home": "index.html", "stamp": "stempelkaart.html", "agents": "ai-agents.html",
         "custom": "maatwerk.html", "work": "klanten.html", "about": "over.html", "contact": "contact.html"}

T = {
 "nl": {
  "nav": [("stamp", "Stempelkaart"), ("agents", "AI-agents"), ("custom", "Maatwerk"), ("work", "Klanten"), ("about", "Over")],
  "login": "Inloggen", "cta": "Neem contact op", "menu": "Menu", "skip": "Naar de inhoud",
  "switch": "EN", "switch_label": "Switch to English",
  "ft_tag": "Software voor ondernemers.",
  "ft_products": "Producten", "ft_company": "OnePlume", "ft_legal": "Juridisch",
  "ft_links_company": [("work", "Klanten"), ("about", "Over OnePlume"), ("contact", "Contact")],
  "ft_legal_links": [("privacy.html", "Privacybeleid"), ("voorwaarden.html", "Algemene voorwaarden"),
                     ("verwerkersovereenkomst.html", "Verwerkersovereenkomst")],
  "ft_products_links": [("stamp", "Stempelkaart & cadeaubonnen"), ("agents", "AI-klantenservice"), ("custom", "Websites, merk & software")],
  "kvk": "KvK 91325692",
 },
 "en": {
  "nav": [("stamp", "Stamp card"), ("agents", "AI agents"), ("custom", "Custom work"), ("work", "Clients"), ("about", "About")],
  "login": "Log in", "cta": "Get in touch", "menu": "Menu", "skip": "Skip to content",
  "switch": "NL", "switch_label": "Naar Nederlands",
  "ft_tag": "Software for business owners.",
  "ft_products": "Products", "ft_company": "OnePlume", "ft_legal": "Legal (Dutch)",
  "ft_links_company": [("work", "Clients"), ("about", "About OnePlume"), ("contact", "Contact")],
  "ft_legal_links": [("privacy.html", "Privacy policy"), ("voorwaarden.html", "Terms and conditions"),
                     ("verwerkersovereenkomst.html", "Data processing agreement")],
  "ft_products_links": [("stamp", "Stamp card & gift cards"), ("agents", "AI customer service"), ("custom", "Websites, brand & software")],
  "kvk": "Chamber of Commerce 91325692",
 },
}


def href(lang, key, anchor=""):
    """Link from a page in `lang` to page `key` in the same language."""
    return FILES[key] + anchor


def root(lang):
    return "" if lang == "nl" else "../"


# ---------------------------------------------------------------- real clients
CLIENTS = {
 "suki": dict(name="Suki Matcha Club", short="Suki", logo="suki-logo.png", pc="#FBF2E0", tc="#1f2a19", sc="#ffffff",
              strip="url({r}images/clients/suki-strip.jpg) center / cover", dim=0, total=7, start=3, img_stamps=True,
              simg="suki-stamp.png", sfill="transparent", card="Matcha Member", reward="Free Matcha", hi="HI SANNE!"),
 "casa": dict(name="Casa Di David Deli", short="Casa di David", logo="casa-logo.png", pc="#ffffff", tc="#111111", sc="#c9a45c",
              strip="url({r}images/clients/casa-logo.png) 50% 30% / 70% no-repeat, #11121c", dim=.55, total=10, start=5, img_stamps=False,
              simg="casa-stamp.jpg", sfill="#ffffff", card="Stempelkaart", reward="Gratis Focaccia", hi="HI DAAN!"),
 "exc": dict(name="EXCLUSIVITHEE", short="Exclusivithee", logo="exc-logo.jpg", pc="#ffffff", tc="#111111", sc="#ffffff",
             strip="url({r}images/clients/exc-strip.png) center / cover, #fff", dim=.4, total=9, start=3, img_stamps=False,
             simg="exc-logo.jpg", sfill="#96a59e", card="Stampscard", reward="Free Drink", hi="HI NOOR!"),
}
CLIENT_ORDER = ["casa", "suki", "exc"]


def wp(key, lang, r="", done=None, cls=""):
    c = CLIENTS[key]
    done = c["start"] if done is None else done
    lab_card, lab_rew = ("Kaart", "Beloning") if lang == "nl" else ("Card", "Reward")
    simg = f"url(/images/clients/{c['simg']})"
    stamps = "".join(f'<span class="wp-s{" on" if i < done else ""}"></span>' for i in range(c["total"]))
    style = (f'--pc:{c["pc"]};--tc:{c["tc"]};--sc:{c["sc"]};--simg:{simg};--sfill:{c["sfill"]}')
    return (f'<div class="wp{" img-stamps" if c["img_stamps"] else ""}{(" " + cls) if cls else ""}" style="{style}" data-client="{key}" '
            f'data-done="{done}" data-total="{c["total"]}" data-name="{escape(c["name"])}" data-reward="{escape(c["reward"])}" '
            f'data-logo="{r}images/clients/{c["logo"]}" role="img" aria-label="{escape(c["name"])}: {done}/{c["total"]}">'
            f'<div class="wp-hd"><img class="wp-logo" src="{r}images/clients/{c["logo"]}" alt=""><span class="wp-name">{escape(c["name"])}</span><span class="wp-hi">{c["hi"]}</span></div>'
            f'<div class="wp-strip" style="background:{c["strip"].format(r=r)};--dim:{c["dim"]}"><div class="wp-stamps">{stamps}</div></div>'
            f'<div class="wp-fields"><div><small>{lab_card}</small><span>{escape(c["card"])}</span></div>'
            f'<div><small>{lab_rew}</small><span>{escape(c["reward"])}</span></div><div class="wp-count"><small>&nbsp;</small><span class="wp-n">{done}/{c["total"]}</span></div></div>'
            f'<div class="wp-qr"><img src="{r}images/clients/qr.svg" alt=""><div class="wp-n2">{done}/{c["total"]}</div></div></div>')


def phone(lang, r=""):
    cards = []
    for i, k in enumerate(CLIENT_ORDER):
        cards.append(wp(k, lang, r, cls=("" if i == 0 else ("peek" if i == 1 else "back"))))
    t_ok = "Stempel erbij! Nog {left} tot je {reward}." if lang == "nl" else "Stamp added! {left} more until your {reward}."
    t_full = "Kaart vol! Je {reward} staat klaar." if lang == "nl" else "Card full! Your {reward} is ready."
    now = "nu" if lang == "nl" else "now"
    return (f'<div class="phone-wrap"><div class="phone"><div class="phone-screen"><span class="phone-time">09:41</span><span class="phone-title">Wallet</span>'
            f'<div class="toast" id="toast" aria-live="polite" data-ok="{escape(t_ok)}" data-full="{escape(t_full)}"><img alt="" id="toastImg" src="{r}images/clients/casa-logo.png">'
            f'<div><small>{now}</small><b id="toastName">Casa Di David Deli</b><span id="toastText"></span></div></div>'
            f'<div class="deck" id="deck">{"".join(cards)}</div></div></div></div>')


def stage(lang, r=""):
    """Stamp card showcase: Suki in front, the others fan out on scroll; a running label left, notifications right."""
    nl = lang == "nl"
    label = (["Digitale stempelkaart voor jouw zaak", "In Apple en Google Wallet", "Geen app nodig", "In je eigen stijl"] if nl else
             ["A digital stamp card for your business", "In Apple and Google Wallet", "No app needed", "In your own style"])
    lab = "".join(f'<span>{t}</span><i></i>' for t in label)
    now = "nu" if nl else "now"
    notes = ([("suki", "Je bent in de buurt", "Kom langs bij Suki Matcha Club en spaar je volgende stempel."),
              ("casa", "Je kaart is vol", "Je gratis focaccia staat klaar bij Casa di David."),
              ("suki", "Kerstactie", "Tot en met 24 december dubbele stempels op elke matcha."),
              ("exc", "Stempel erbij", "Nog 6 stempels tot je gratis drankje."),
              ("casa", "We missen je", "Al een tijdje niet geweest? Deze week een extra stempel."),
              ("exc", "Nieuwe thee binnen", "Proef de winterblend, alleen voor kaarthouders.")] if nl else
             [("suki", "You're nearby", "Drop by Suki Matcha Club and collect your next stamp."),
              ("casa", "Your card is full", "Your free focaccia is ready at Casa di David."),
              ("suki", "Christmas offer", "Double stamps on every matcha until 24 December."),
              ("exc", "Stamp added", "6 more stamps until your free drink."),
              ("casa", "We miss you", "Haven't seen you in a while? An extra stamp this week."),
              ("exc", "New tea in", "Taste the winter blend, for card holders only.")])
    nt = "".join(f'<div class="nt"><img src="{r}images/clients/{CLIENTS[k]["logo"]}" alt=""><div><p><b>{escape(CLIENTS[k]["short"])}</b><small>{now}</small></p>'
                 f'<strong>{escape(a)}</strong><span>{escape(b)}</span></div></div>' for k, a, b in notes)
    fan = "".join(f'<div class="sf sf-{pos}">{wp(k, lang, r)}</div>' for k, pos in (("casa", "l"), ("exc", "r"), ("suki", "c")))
    return (f'<div class="stage" id="stage"><div class="st-label" aria-hidden="true"><div class="st-lt">{lab}{lab}{lab}</div></div>'
            f'<div class="st-fan">{fan}</div>'
            f'<div class="st-notes" aria-hidden="true"><div class="st-nt">{nt}{nt}</div></div></div>')


def band(lang, r=""):
    label = "Zij sparen al met OnePlume" if lang == "nl" else "Already collecting with OnePlume"
    items = "".join(f'<span class="mq"><img src="{r}images/clients/{CLIENTS[k]["logo"]}" alt="">{escape(CLIENTS[k]["short"])}</span>' for k in CLIENT_ORDER)
    return (f'<section class="band"><div class="wrap band-in"><span class="band-label">{label}</span>'
            f'<div class="marquee"><div class="marquee-track">{items * 4}</div></div></div></section>')


# ---------------------------------------------------------------- hero bar + brand boards
SERVICES = [  # key, nl, en, mock
    ("loyalty", "stempelkaarten", "loyalty cards", "pass"), ("gift", "cadeaubonnen", "gift cards", "pass"),
    ("ai", "AI-klantenservice", "AI customer service", "call"), ("voice", "stemagents", "voice agents", "call"),
    ("web", "websites", "websites", "site"), ("shop", "webshops", "online shops", "site"),
    ("software", "software", "software", "dash"), ("dash", "dashboards", "dashboards", "dash"),
    ("brand", "merkidentiteit", "brand identity", "brand"), ("auto", "automatisering", "automation", "dash"),
]
SECTORS = [
    ("cafes", "cafés", "cafés"), ("deli", "delicatessen", "delis"), ("tea", "theemerken", "tea brands"),
    ("matcha", "matchabars", "matcha bars"), ("bubble", "bubble tea", "bubble tea shops"), ("food", "restaurants", "restaurants"),
    ("nails", "nagelstudio's", "nail studios"), ("beauty", "fashion & beauty", "fashion & beauty"),
    ("salons", "kappers & salons", "hair & beauty salons"), ("retail", "winkels", "shops"),
    ("owners", "ondernemers", "business owners"), ("chains", "ketens", "chains"),
]
SECTOR_CLIENT = {"cafes": "suki", "matcha": "suki", "deli": "casa", "tea": "exc"}
REEL = [("loyalty", "cafes"), ("loyalty", "deli"), ("loyalty", "tea"), ("web", "nails"), ("brand", "beauty"), ("software", "owners")]

BOARDS = {
 "suki": dict(city="", a="suki-field.jpg", b="suki-cup.jpg", d="suki-bar.jpg", brand_bg="#FBF2E0", brand_fg="#345028",
              sub={"nl": "Matcha Member · Free Matcha", "en": "Matcha Member · Free Matcha"}, pass_bg="#345028", logo_w=None),
 "casa": dict(city="Amsterdam", a="casa-focaccia.jpg", b="casa-pass.jpg", d=None, brand_bg="#11121c", brand_fg="#d8bf8a",
              sub={"nl": "Delicatezze Italiane · Singel", "en": "Delicatezze Italiane · Singel"}, pass_bg="#e9dfc9"),
 "exc": dict(city="", a="exc-teapot.jpg", b="exc-scoop.jpg", d=None, brand_bg="#96a59e", brand_fg="#ffffff",
             sub={"nl": "Premium thee & meer", "en": "Premium tea & more"}, pass_bg="#e8ece6"),
}


def stamps_tile(key, r):
    c = CLIENTS[key]
    on = min(c["total"], c["start"] + 3)
    cells = "".join(f'<span class="{"on" if i < on else ""}"></span>' for i in range(10 if c["total"] >= 10 else c["total"]))
    bg = {"casa": "#11121c", "exc": "#9aa8a1"}.get(key, "#222")
    return (f'<div class="t t-stamps" style="background:{bg};--sc:{c["sc"]};--sfill:{c["sfill"]};--simg:url(/images/clients/{c["simg"]})">'
            f'<div class="big">{cells}</div></div>')


def board(key, lang, r, on=False, extra=""):
    c, b = CLIENTS[key], BOARDS[key]
    brand = (f'<div class="t t-brand" style="background:{b["brand_bg"]};color:{b["brand_fg"]}">'
             f'<img class="logo{" mul" if key == "suki" else ""}" src="{r}images/clients/{c["logo"]}" alt="">'
             f'<div><div class="bn">{escape(c["name"])}</div><div class="bs">{escape(b["sub"][lang])}</div></div></div>')
    pss = f'<div class="t t-pass" style="background:{b["pass_bg"]}">{wp(key, lang, r)}</div>'
    d = f'<div class="t"><img src="{r}images/clients/{b["d"]}" alt="" loading="lazy"></div>' if b["d"] else stamps_tile(key, r)
    return (f'<div class="board{" on" if on else ""}" data-board="{key}"{extra}>'
            f'<div class="t t-a"><img src="{r}images/clients/{b["a"]}" alt="{escape(c["name"])}" loading="{"eager" if on else "lazy"}"></div>'
            f'<div class="t"><img src="{r}images/clients/{b["b"]}" alt="" loading="lazy"></div>'
            f'{brand}{d}{pss}</div>')


def site_mock():
    return '<div class="site-mk"><div class="sb"><i></i><i></i><i></i></div><div class="sc"><b></b><em></em><em></em><u></u><s></s></div></div>'


def generic_board(lang, r):
    t = ("Nog geen project voor deze combinatie. Wel iets voor jouw zaak?", "Neem contact op") if lang == "nl" else \
        ("No project for this combination yet. Something for your business?", "Get in touch")
    gs = ("Op maat gemaakt, in de stijl van jouw zaak." if lang == "nl" else "Made to measure, in the style of your business.")
    mocks = (f'<div class="mk" data-mk="pass">{wp("casa", lang, r)}</div><div class="mk" data-mk="call">{call_mock(lang, "Jouw zaak" if lang == "nl" else "Your business", r)}</div>'
             f'<div class="mk" data-mk="dash">{dash_mock(lang)}</div><div class="mk" data-mk="site">{site_mock()}</div>')
    return (f'<div class="board" data-board="generic"><div class="t t-a t-ink"><div class="gt" id="gTitle"></div><div class="gs">{gs}</div></div>'
            f'<div class="t t-wide t-mock">{mocks}</div>'
            f'<div class="t t-wide t-neon"><p>{t[0]}</p><a class="btn" href="{href(lang, "contact")}" style="align-self:flex-start">{t[1]} {ARROW}</a></div></div>')


SLIDES = {  # client slides: three panes each (file or ("brand", key)), focus per file
 "suki": dict(s="loyalty", c="cafes", panes=["suki-cup.jpg", ("mock", "call"), ("shot", "dash-helder.jpg")],
              desc={"nl": "Digitale stempelkaart in de Wallet. Elke stempel is een matchaglas in hun eigen bonsaiboom.",
                    "en": "A digital stamp card in the Wallet. Every stamp is a matcha glass in their own bonsai tree."}),
 "casa": dict(s="loyalty", c="deli", panes=["casa-pass.jpg", ("mock", "kit"), "casa-focaccia.jpg"],
              desc={"nl": "Stempelkaart voor de Italiaanse deli aan de Singel. Tien stempels, één gratis focaccia.",
                    "en": "Stamp card for the Italian deli on the Singel. Ten stamps, one free focaccia."}),
 "exc": dict(s="loyalty", c="tea", panes=["exc-teapot.jpg", ("mock", "site"), ("brand", "exc")],
             desc={"nl": "Een rustige, chique stempelkaart in salie en wit, met hun eigen embleem als stempel.",
                   "en": "A calm, elegant stamp card in sage and white, with their own emblem as the stamp."}),
}
GEN = {  # generic slides by mock type
 "pass": "neon", "call": "ink", "dash": "soft", "site": "neon", "brand": "ink",
}
REEL = [("loyalty", "cafes"), ("web", "nails"), ("loyalty", "deli"), ("brand", "beauty"), ("loyalty", "tea"), ("software", "owners")]


def pane_html(p, r, lang):
    if isinstance(p, tuple) and p[0] == "shot":
        return f'<div class="pane pane-shot"><img src="{r}images/clients/{p[1]}" alt="" loading="lazy" decoding="async"></div>'
    if isinstance(p, tuple) and p[0] == "mock":
        if p[1] == "call":
            return f'<div class="pane gpane" style="background:var(--ink)"><div class="gp-in">{call_mock(lang, "Jouw zaak" if lang == "nl" else "Your business", r)}</div></div>'
        if p[1] == "site":
            return f'<div class="pane gpane" style="background:var(--neon)"><div class="gp-in"><div style="width:100%">{site_mock()}</div></div></div>'
        kit = ('<div class="kit"><div class="kit-type"><span class="aa">Aa</span><span class="kit-l">Display · Body</span></div>'
               '<div class="kit-sw"><i style="background:#0b0b0c"></i><i style="background:#f4efe6"></i><i style="background:#c9a45c"></i><i style="background:#d6ff7a"></i><i style="background:#2f4a3a"></i></div></div>')
        return f'<div class="pane gpane" style="background:#2b2b2e"><div class="gp-in">{kit}</div></div>'
    if isinstance(p, tuple):
        c, b = CLIENTS[p[1]], BOARDS[p[1]]
        return (f'<div class="pane pane-brand" style="background:{b["brand_bg"]};color:{b["brand_fg"]}">'
                f'<img class="logo" src="{r}images/clients/{c["logo"]}" alt=""><div class="pb-pass">{wp(p[1], lang, r)}</div></div>')
    return f'<div class="pane"><img src="{r}images/clients/{p}" alt="" loading="lazy" decoding="async"></div>'


def gen_slide(kind, lang, r):
    """Generic slide: three panes, the middle one plain so the filter bar sits on a calm colour."""
    biz = "Jouw zaak" if lang == "nl" else "Your business"
    wave = '<div class="big-wave" aria-hidden="true">' + "".join("<i></i>" for _ in range(22)) + "</div>"
    kpis = ('<div class="big-kpis">' + "".join(f'<div><b>{a}</b><small>{b}</small></div>' for a, b in
            ([("€ 1.284", "omzet vandaag"), ("312", "bestellingen deze week"), ("86", "nieuwe klanten")] if lang == "nl" else
             [("€1,284", "revenue today"), ("312", "orders this week"), ("86", "new customers")])) + "</div>")
    kit_a = ('<div class="kit"><div class="kit-type"><span class="aa">Aa</span><span class="kit-l">Display · Body</span></div>'
             '<div class="kit-sw"><i style="background:#0b0b0c"></i><i style="background:#f4efe6"></i><i style="background:#c9a45c"></i><i style="background:#d6ff7a"></i><i style="background:#2f4a3a"></i></div></div>')
    kit_b = '<div class="kit"><div class="kit-row"><div class="kit-mark"><span></span></div><div class="kit-lines"><b></b><em></em><em></em></div></div></div>'
    P = {  # (bg1, content1, bg-middle, bg3, content3)
        "pass": ("#e9dfc9", wp("casa", lang, r), "var(--ink)", "#e8ece6", wp("exc", lang, r)),
        "call": ("var(--ink)", call_mock(lang, biz, r), "var(--neon)", "var(--ink)", wave),
        "dash": ("#e9e8e3", f'<div style="width:100%">{dash_mock(lang)}</div>', "var(--ink)", "#e9e8e3", kpis),
        "site": ("var(--neon)", f'<div style="width:100%">{site_mock()}</div>', "var(--ink)", "var(--neon)", f'<div style="width:62%">{site_mock()}</div>'),
        "brand": ("#2b2b2e", kit_a, "var(--neon)", "#2b2b2e", kit_b),
    }[kind]
    return (f'<div class="slide gen" data-key="g-{kind}"><div class="panes">'
            f'<div class="pane gpane" style="background:{P[0]}"><div class="gp-in">{P[1]}</div></div>'
            f'<div class="pane" style="background:{P[2]}"></div>'
            f'<div class="pane gpane" style="background:{P[3]}"><div class="gp-in">{P[4]}</div></div></div></div>')


# ---------------------------------------------------------------- audiences per service (hero filter)
AUD = {  # key: (nl, en)
 "accountants": ("accountants", "accountants"), "advocaten": ("advocatenkantoren", "law firms"),
 "auto": ("autobedrijven & dealers", "car dealers & garages"), "bakkers": ("bakkerijen", "bakeries"),
 "barbers": ("barbershops", "barbershops"), "beauty": ("fashion & beauty", "fashion & beauty"),
 "bloemisten": ("bloemisten", "florists"), "boetieks": ("boetieks", "boutiques"),
 "bouw": ("bouwbedrijven", "construction companies"), "bubble": ("bubble tea", "bubble tea shops"),
 "cafes": ("cafés", "cafés"), "catering": ("cateraars", "caterers"), "coaches": ("coaches & trainers", "coaches & trainers"),
 "delis": ("delicatessen", "delis"), "events": ("eventlocaties", "event venues"), "fietsen": ("fietsenwinkels", "bike shops"),
 "fotografen": ("fotografen", "photographers"), "fysio": ("fysiotherapeuten", "physiotherapists"),
 "gyms": ("sportscholen & studio's", "gyms & studios"), "hotels": ("hotels & B&B's", "hotels & B&Bs"),
 "ijs": ("ijssalons", "ice cream shops"), "installateurs": ("installateurs", "installers"), "juweliers": ("juweliers", "jewellers"),
 "kapsalons": ("kapsalons", "hair salons"), "ketens": ("ketens & franchises", "chains & franchises"),
 "kinderopvang": ("kinderopvang", "childcare"), "klus": ("klusbedrijven", "handyman services"),
 "lunchrooms": ("lunchrooms", "lunchrooms"), "makelaars": ("makelaars", "real estate agents"),
 "makeup": ("make-upartiesten & salons", "makeup artists & salons"), "matcha": ("matchabars", "matcha bars"),
 "nagels": ("nagelstudio's", "nail studios"), "parfum": ("parfumerieën", "perfume shops"), "pastry": ("patisserieën", "pastry shops"),
 "private": ("private brands", "private label brands"), "restaurants": ("restaurants", "restaurants"),
 "schilders": ("schildersbedrijven", "painters"), "schoonheid": ("schoonheidsspecialisten", "beauty specialists"),
 "schoonmaak": ("schoonmaakbedrijven", "cleaning companies"), "spa": ("spa's & wellness", "spas & wellness"),
 "tandartsen": ("tandartsen & klinieken", "dentists & clinics"), "thee": ("theewinkels & theemerken", "tea shops & tea brands"),
 "transport": ("transport & logistiek", "transport & logistics"), "uitzend": ("uitzendbureaus", "staffing agencies"),
 "verhuis": ("verhuisbedrijven", "moving companies"), "wasstraat": ("wasstraten", "car washes"),
 "webshops": ("webshops", "online stores"), "winkels": ("winkels", "retail shops"), "workshops": ("workshops", "workshops"),
 "yoga": ("yoga & pilates", "yoga & pilates"), "zzp": ("zzp'ers & freelancers", "freelancers"),
}
HOSPITALITY = ["bakkers", "bubble", "cafes", "delis", "ijs", "lunchrooms", "matcha", "pastry", "restaurants", "thee"]
BEAUTY = ["barbers", "kapsalons", "makeup", "nagels", "schoonheid", "spa"]
SERVICE_TRADES = ["bouw", "installateurs", "klus", "schilders", "schoonmaak", "verhuis", "transport", "wasstraat"]
PROS = ["accountants", "advocaten", "coaches", "fysio", "makelaars", "tandartsen", "uitzend", "zzp", "kinderopvang"]
SERVICE_AUD = {
 "loyalty": HOSPITALITY + BEAUTY + ["bloemisten", "boetieks", "fietsen", "gyms", "ketens", "parfum", "wasstraat", "winkels", "yoga"],
 "gift": HOSPITALITY + BEAUTY + ["bloemisten", "boetieks", "events", "fotografen", "gyms", "hotels", "juweliers", "parfum", "winkels", "workshops", "yoga"],
 "ai": ["auto", "barbers", "hotels", "kapsalons", "ketens", "nagels", "restaurants", "schoonheid", "spa", "webshops", "gyms"] + SERVICE_TRADES + PROS,
 "voice": ["auto", "hotels", "kapsalons", "ketens", "nagels", "restaurants", "schoonheid", "spa", "gyms", "barbers"] + SERVICE_TRADES + PROS,
 "web": list(AUD.keys()),
 "shop": ["bakkers", "beauty", "bloemisten", "boetieks", "catering", "delis", "fietsen", "juweliers", "matcha", "parfum", "pastry", "private", "thee", "winkels", "workshops"],
 "software": ["auto", "catering", "events", "gyms", "hotels", "ketens", "restaurants", "webshops", "winkels"] + SERVICE_TRADES + PROS,
 "dash": ["auto", "cafes", "catering", "gyms", "hotels", "ketens", "restaurants", "webshops", "winkels"] + SERVICE_TRADES + PROS,
 "brand": HOSPITALITY + BEAUTY + ["beauty", "boetieks", "bouw", "catering", "coaches", "fotografen", "gyms", "juweliers", "makelaars", "parfum", "private", "webshops", "yoga", "zzp"],
 "auto": ["auto", "catering", "hotels", "ketens", "restaurants", "webshops", "winkels"] + SERVICE_TRADES + PROS,
}
SECTOR_CLIENT = {"cafes": "suki", "matcha": "suki", "delis": "casa", "thee": "exc"}
CLIENT_SERVICES = ["loyalty"]  # their real work with us: stamp cards only
WEB_WORK = {  # website designs shown for websites + audience
 "bouw": dict(key="w-arland", img="web-arland.jpg", name="Arland Group",
              desc={"nl": "Website voor een bouwbedrijf. Krachtig, helder en gebouwd om projecten te laten zien.",
                    "en": "Website for a construction company. Bold, clear and built to show off projects."}),
 "advocaten": dict(key="w-vdberg", img="web-vdberg.jpg", name="Van der Berg Advocaten",
                   desc={"nl": "Website voor een advocatenkantoor. Rustig, chique en gericht op vertrouwen.",
                         "en": "Website for a law firm. Calm, refined and built on trust."}),
}
SERVICE_SHOT = {  # one designed example per service, used for every audience
 "dash": dict(key="d-helder", img="dash-helder.jpg", name={"nl": "Dashboard op maat", "en": "Custom dashboard"},
              desc={"nl": "Voorbeeld: planning, omzet en opdrachten van een schoonmaakbedrijf op één scherm.",
                    "en": "Example: a cleaning company's schedule, revenue and jobs on one screen."}),
}
SERVICE_SHOT["software"] = dict(key="s-portal", img="software-portal.jpg", name={"nl": "Software op maat", "en": "Custom software"},
              desc={"nl": "Voorbeeld: klantportaal en app voor een fysiotherapiepraktijk, met afspraken, facturen en documenten.",
                    "en": "Example: client portal and app for a physiotherapy practice, with appointments, invoices and documents."})
SERVICE_SHOT["auto"] = SERVICE_SHOT["dash"]
REEL = [("loyalty", "cafes"), ("loyalty", "delis"), ("loyalty", "thee"), ("ai", "kapsalons"), ("dash", "schoonmaak"), ("web", "bouw"), ("web", "advocaten")]


def showreel(lang, r):
    import json
    li = 1 if lang == "nl" else 2
    serv = {s[0]: s[li] for s in SERVICES}
    mock = {s[0]: s[3] for s in SERVICES}
    mock["brand"] = "brand"
    sect = {k: v[li - 1] for k, v in AUD.items()}
    caps = {k: {"name": CLIENTS[k]["name"] if k != "casa" else "Casa di David", "desc": SLIDES[k]["desc"][lang],
                "href": href(lang, "work", "#" + k)} for k in SLIDES}
    made = "Op maat" if lang == "nl" else "Made to measure"
    gdesc = ("{s} voor {c}. Nog geen project, wel iets voor jouw zaak?" if lang == "nl" else "{s} for {c}. No project yet. Something for your business?")
    other = "jouw zaak" if lang == "nl" else "your business"
    lab_s, lab_c = ("Kies wat we maken", "Kies voor wie") if lang == "nl" else ("Choose what we make", "Choose who for")
    lead_in, mid = ("Wij maken", "voor") if lang == "nl" else ("We make", "for")
    data = {"serv": serv, "sect": sect, "mock": mock, "client": SECTOR_CLIENT, "clientServ": CLIENT_SERVICES, "caps": caps, "reel": REEL,
            "web": {k: {"key": v["key"], "name": v["name"], "desc": v["desc"][lang]} for k, v in WEB_WORK.items()},
            "svcShot": {k: {"key": v["key"], "name": v["name"][lang], "desc": v["desc"][lang]} for k, v in SERVICE_SHOT.items()},
            "aud": SERVICE_AUD, "close": "Sluiten" if lang == "nl" else "Close", "labS": lab_s, "labC": lab_c,
            "lead": lead_in, "mid": mid, "other": other, "otherLabel": "Anders" if lang == "nl" else "Other",
            "search": "Zoek je branche" if lang == "nl" else "Search your industry",
            "none": "Niets gevonden. Kies Anders." if lang == "nl" else "Nothing found. Choose Other.",
            "odesc": "Staat jouw branche er niet bij? Vertel ons wat je zoekt." if lang == "nl" else "Your industry not listed? Tell us what you need.",
            "made": made, "gdesc": gdesc, "contact": href(lang, "contact")}
    # one fixed collage; the filter bar focuses a tile, hover (or a tap on phones) pops it out
    serv = {"all": "alles" if lang == "nl" else "everything", **serv}
    data["serv"] = serv
    data["sect"] = {"any": "elke zaak" if lang == "nl" else "every business", **sect}
    nl = lang == "nl"
    T = [  # key, image, services, sectors, default-for-services, link, name, desc
     ("sukicup", "suki-cup.jpg", "loyalty gift", "cafes matcha", "", href(lang, "work", "#suki"), "Suki Matcha Club", SLIDES["suki"]["desc"][lang]),
     ("casapass", "casa-pass.jpg", "loyalty gift", "delis", "", href(lang, "work", "#casa"), "Casa di David", SLIDES["casa"]["desc"][lang]),
     ("exctea", "exc-teapot.jpg", "loyalty gift", "thee", "", href(lang, "work", "#exc"), "EXCLUSIVITHEE", SLIDES["exc"]["desc"][lang]),
     ("arland", "web-arland.jpg", "web shop", "bouw", "web shop", href(lang, "custom"), "Arland Group", WEB_WORK["bouw"]["desc"][lang]),
     ("call", None, "ai voice", "", "ai voice", href(lang, "agents"), "AI-medewerker" if nl else "AI staff",
      "Neemt de telefoon op, beantwoordt vragen en plant afspraken in. Dag en nacht." if nl else "Answers the phone, handles questions and books appointments. Day and night."),
     ("pass", "WALLET", "loyalty gift", "", "loyalty gift", href(lang, "stamp"), "Stempelkaart" if nl else "Stamp card",
      "Een digitale stempelkaart in Apple en Google Wallet, in de eigen stijl van elke zaak. Vanaf €34,99 per maand." if nl else
      "A digital stamp card in Apple and Google Wallet, in each business's own style. From €34.99 a month."),
     ("vdberg", "web-vdberg.jpg", "web shop", "advocaten", "", href(lang, "custom"), "Van der Berg Advocaten", WEB_WORK["advocaten"]["desc"][lang]),
     ("dash", "dash-helder.jpg", "dash auto software", "", "dash auto software", href(lang, "custom"), SERVICE_SHOT["dash"]["name"][lang], SERVICE_SHOT["dash"]["desc"][lang]),
    ]
    gen_name = "Op maat" if nl else "Made to measure"
    slides = ""
    def ph(f):
        return f'<div class="pn"><img src="{r}images/clients/{f}" alt="" decoding="async"></div>'
    def pas(c, bg):
        return f'<div class="pn pn-pass" style="background:{bg}"><div class="pn-c">{wp(c, lang, r)}</div></div>'
    PANES = {
     "sukicup": ph("suki-cup.jpg") + ph("suki-field.jpg") + ph("suki-bar.jpg"),
     "casapass": ph("casa-pass.jpg") + ph("casa-focaccia.jpg") + pas("casa", "#e9dfc9"),
     "exctea": ph("exc-teapot.jpg") + ph("exc-scoop.jpg") + pas("exc", "#e5ebe4"),
    }
    for k, img, sv, sc, df, lk, nm, ds in T:
        if k in PANES:
            inner = f'<div class="pns">{PANES[k]}</div>'
        elif img == "WALLET":
            stack = "".join(f'<div class="ws ws{i}">{wp(c, lang, r)}</div>' for i, c in enumerate(("exc", "casa", "suki")))
            inner = f'<div class="tl-mock"><div class="wstack">{stack}</div></div>'
        elif img:
            inner = (f'<img class="sl-bg" src="{r}images/clients/{img}" alt="" decoding="async">'
                     f'<img class="sl-fg" src="{r}images/clients/{img}" alt="" decoding="async">')
        else:
            inner = f'<div class="tl-mock">{call_mock(lang, "Jouw zaak" if nl else "Your business", r)}</div>'
        slides += (f'<a class="sl3 sl3-{k}" href="{lk}" data-s="{sv}" data-c="{sc}" data-def="{df}" data-name="{escape(nm)}" data-desc="{escape(ds)}" tabindex="-1">{inner}</a>')
    slides += (f'<a class="sl3 sl3-gen" href="{href(lang, "contact")}" data-s="" data-c="" data-def="" data-name="{gen_name}" data-desc="" tabindex="-1">'
               f'<span class="gen3"><b class="gen3-s"></b><span>{"Nog geen project om te laten zien. Wel iets voor jouw zaak? Vertel ons wat je zoekt." if nl else "No project to show yet. Something for your business? Tell us what you need."}</span></span></a>')
    data["genDesc"] = gdesc
    s0, c0 = REEL[0]
    lead_in, mid = ("Wij maken", "voor") if nl else ("We make", "for")
    caret = '<svg class="caret" viewBox="0 0 20 20" aria-hidden="true"><path d="M5 8l5 5 5-5" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    h1 = "OnePlume: stempelkaarten, AI-klantenservice, websites, merkidentiteit en software" if nl else "OnePlume: loyalty cards, AI customer service, websites, brand identity and software"
    return f'''<section class="hero4" id="reel" aria-roledescription="carousel">
  <h1 class="sr-only">{h1}</h1>
  <div class="bar3"><span class="fl1"><span>{lead_in}</span>
    <button type="button" class="word" aria-haspopup="dialog" aria-expanded="false" aria-label="{lab_s}" data-pick="s"><span class="word-t">{escape(serv[s0])}</span>{caret}</button></span>
    <span class="fl2"><span>{mid}</span>
    <button type="button" class="word" aria-haspopup="dialog" aria-expanded="false" aria-label="{lab_c}" data-pick="c"><span class="word-t">{escape(data["sect"][c0])}</span>{caret}</button></span></div>
  <div class="frame3">{slides}</div>
  <a class="cap3" id="cap" href="#"><b id="capName"></b><span id="capDesc"></span></a>
  <script type="application/json" id="reelData">{json.dumps(data, ensure_ascii=False)}</script>
</section>'''


# ---------------------------------------------------------------- mocks
def pass_mock(name="Kofi", color="#1d3b2a", reward="Gratis cappuccino", done=6, total=10, lang="nl", new=True):
    lbl_reward = "Beloning" if lang == "nl" else "Reward"
    lbl_left = (f"Nog {total - done} stempels" if lang == "nl" else f"{total - done} stamps to go")
    cells = []
    for i in range(total):
        if i < done - (1 if new else 0):
            cells.append('<span class="stamp on">●</span>')
        elif new and i == done - 1:
            cells.append('<span class="stamp new">●</span>')
        else:
            cells.append('<span class="stamp"></span>')
    return (f'<div class="pass" style="background:{color}" role="img" aria-label="{escape(name)} wallet pass">'
            f'<div class="pass-top"><span class="pass-logo">{escape(name)}</span><span>{done}/{total}</span></div>'
            f'<div class="pass-label">{lbl_reward}</div><div class="pass-reward">{escape(reward)}</div>'
            f'<div class="stamps">{"".join(cells)}</div><div class="pass-qr"></div>'
            f'<div class="pass-foot"><span>{lbl_left}</span><span>Apple · Google Wallet</span></div></div>')


def gift_mock(lang):
    lbl, sub, foot = ("Saldo", "Cadeaubon van Sanne", "Deels gebruikt") if lang == "nl" else ("Balance", "Gift card from Sanne", "Partly used")
    amt = "€ 32,50" if lang == "nl" else "€32.50"
    return (f'<div class="pass" style="background:#3b2430" role="img" aria-label="Gift card">'
            f'<div class="pass-top"><span class="pass-logo">{"Jouw zaak" if lang == "nl" else "Your shop"}</span><span>{sub}</span></div>'
            f'<div class="pass-label">{lbl}</div><div class="pass-reward" style="font:700 38px var(--display);letter-spacing:-.03em">{amt}</div>'
            f'<div class="pass-qr"></div><div class="pass-foot"><span>{foot}</span><span>Apple · Google Wallet</span></div></div>')


def call_mock(lang, biz="Lune Studio", r=""):
    if lang == "nl":
        status, q, a, q2 = "In gesprek · 00:42", "Hebben jullie zaterdag nog plek voor gellak?", \
            "Ja, zaterdag om 11:30 of 14:00. Zal ik 11:30 voor je vastzetten?", "Graag, 11:30."
    else:
        status, q, a, q2 = "On a call · 00:42", "Do you have time for a gel manicure on Saturday?", \
            "Yes, Saturday at 11:30 or 14:00. Shall I book 11:30 for you?", "Yes please, 11:30."
    bars = "".join("<i></i>" for _ in range(28))
    return (f'<div class="call"><div class="call-head"><div class="call-av"><img src="{r}images/oneplume-logo/oneplume-mark-white.svg" alt=""></div>'
            f'<div><div class="call-name">{escape(biz)} · AI</div><div class="call-status">{status}</div></div></div>'
            f'<div class="wave" aria-hidden="true">{bars}</div>'
            f'<div class="bubble me">{q}</div><div class="bubble">{a}</div><div class="bubble me">{q2}</div>'
            f'<div class="call-lang"><span>NL</span><span>EN</span><span>DE</span><span>TR</span><span>AR</span></div></div>')


def dash_mock(lang):
    k = [("1.284", "Klanten" if lang == "nl" else "Customers"), ("312", "Stempels deze week" if lang == "nl" else "Stamps this week"),
         ("€ 2.140", "Cadeaubonnen" if lang == "nl" else "Gift cards")]
    kp = "".join(f'<div class="kpi"><b>{a}</b><small>{b}</small></div>' for a, b in k)
    hs = [38, 52, 44, 61, 58, 72, 66, 80, 74, 92, 70, 86]
    bars = "".join(f'<i class="{"neo" if i == 9 else ("hi" if i > 6 else "")}" style="height:{h}%"></i>' for i, h in enumerate(hs))
    return (f'<div class="dash" role="img" aria-label="Dashboard"><div class="dash-bar"><i></i><i></i><i></i></div>'
            f'<div class="dash-body"><div class="dash-side"><span></span><span></span><span></span><span></span><span></span></div>'
            f'<div class="dash-main"><div class="kpis">{kp}</div><div class="bars">{bars}</div></div></div></div>')


def site_img(name):
    return os.path.exists(os.path.join(ROOT, "images", "site", name + ".jpg"))


def case(lang, key, title, kind, tags, wide=False, r=""):
    img = (f'<img src="{r}images/site/{key}.jpg" alt="" loading="lazy">' if site_img(key)
           else f'<span class="ph">{escape(title)}</span>')
    tag = "Concept" if lang == "nl" else "Concept"
    return (f'<a class="case{" wide" if wide else ""}" href="{href(lang, "work", "#" + key)}">'
            f'<div class="case-img">{img}</div>'
            f'<div class="case-cap"><div><h3>{escape(title)}</h3><p>{escape(kind)} · {escape(tags)}</p></div>'
            f'<span class="tagline">{tag}</span></div></a>')


# ---------------------------------------------------------------- layout
def page(lang, key, title, desc, body):
    t = T[lang]
    r = root(lang)
    other = "en" if lang == "nl" else "nl"
    other_href = ("en/" if lang == "nl" else "../") + FILES[key]
    if key == "home":
        other_href = "en/" if lang == "nl" else "../"
    self_url = SITE + "/" + ("" if lang == "nl" else "en/") + ("" if key == "home" else FILES[key])
    nl_url = SITE + "/" + ("" if key == "home" else FILES[key])
    en_url = SITE + "/en/" + ("" if key == "home" else FILES[key])

    nav = "".join(f'<a href="{href(lang, k)}"{" aria-current=\"page\"" if k == key else ""}>{escape(n)}</a>'
                  for k, n in t["nav"])
    nav += (f'<div class="nav-extra"><a class="btn btn-sm" href="{href(lang, "contact")}">{t["cta"]}</a>'
            f'<a class="btn btn-sm btn-line" href="{r}login.html">{t["login"]}</a></div>')
    home = "./" if lang == "nl" else "./"
    header = f'''<a class="skip" href="#main">{t["skip"]}</a>
<header class="hd" id="hd"><div class="wrap hd-in">
  <a class="brand" href="{home}" aria-label="OnePlume home"><img src="{r}images/oneplume-logo/oneplume-mark-black.svg" alt=""><span><b>One</b>Plume</span></a>
  <nav class="nav" id="nav" aria-label="{t["menu"]}">{nav}</nav>
  <div class="hd-right">
    <a class="lang" href="{other_href}" hreflang="{other}" aria-label="{t["switch_label"]}">{t["switch"]}</a>
    <a class="login" href="{r}login.html">{t["login"]}</a>
    <a class="btn btn-sm" href="{href(lang, "contact")}">{t["cta"]}</a>
    <button class="menu-btn" id="menuBtn" aria-expanded="false" aria-controls="nav" aria-label="{t["menu"]}"><span></span><span></span><span></span></button>
  </div>
</div></header>'''

    pl = "".join(f'<li><a href="{href(lang, k)}">{escape(n)}</a></li>' for k, n in t["ft_products_links"])
    cl = "".join(f'<li><a href="{href(lang, k)}">{escape(n)}</a></li>' for k, n in t["ft_links_company"])
    ll = "".join(f'<li><a href="{r}{f}">{escape(n)}</a></li>' for f, n in t["ft_legal_links"])
    footer = f'''<footer class="ft"><div class="wrap">
  <div class="ft-grid">
    <div><p class="ft-big">OnePlume</p><p class="muted" style="margin:0">{t["ft_tag"]}</p>
      <p style="margin:18px 0 0"><a href="mailto:info@oneplume.nl">info@oneplume.nl</a></p></div>
    <div><h4>{t["ft_products"]}</h4><ul>{pl}</ul></div>
    <div><h4>{t["ft_company"]}</h4><ul>{cl}<li><a href="{r}login.html">{t["login"]}</a></li></ul></div>
    <div><h4>{t["ft_legal"]}</h4><ul>{ll}</ul></div>
  </div>
  <div class="ft-bottom"><span>© 2026 OnePlume</span><span>{t["kvk"]}</span></div>
</div></footer>'''

    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<link rel="canonical" href="{self_url}">
<link rel="alternate" hreflang="nl" href="{nl_url}">
<link rel="alternate" hreflang="en" href="{en_url}">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{self_url}">
<meta property="og:image" content="{SITE}/images/og-oneplume.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#ffffff">
<link rel="icon" type="image/png" sizes="32x32" href="{r}images/oneplume-logo/favicon-32.png">
<link rel="icon" type="image/png" sizes="64x64" href="{r}images/oneplume-logo/favicon-64.png">
<link rel="apple-touch-icon" href="{r}images/oneplume-logo/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{FONTS}" rel="stylesheet">
<link rel="stylesheet" href="{r}css/site.css">
</head>
<body>
{header}
<main id="main">
{body}
</main>
{footer}
<script src="{r}js/site.js" defer></script>
</body>
</html>
'''


def cta_band(lang):
    if lang == "nl":
        h, p, b = "Laten we kennismaken.", "Vertel wat je zaak nodig heeft. Je krijgt binnen één werkdag antwoord.", "Neem contact op"
    else:
        h, p, b = "Let's talk.", "Tell us what your business needs. You'll hear back within one working day.", "Get in touch"
    return (f'<section class="sec-tight"><div class="wrap"><div class="cta"><div><h2>{h}</h2><p>{p}</p></div>'
            f'<a class="btn" href="{href(lang, "contact")}">{b} {ARROW}</a></div></div></section>')


# ---------------------------------------------------------------- pages
def home(lang):
    r = root(lang)
    if lang == "nl":
        h1 = "De tools achter goede zaken."
        lead = "OnePlume is een studio uit Leiden. We bouwen stempelkaarten, AI-klantenservice, websites, merkidentiteit en software waarmee ondernemers groeien."
        b1, b2, note = "Neem contact op", "Bekijk onze klanten", "Uit Leiden, voor heel Nederland."
        rows = [
            ("stamp", "Stempelkaart", "Een digitale stempelkaart en cadeaubonnen in Apple en Google Wallet. Klanten sparen zonder app en komen vaker terug.", "Vanaf €34,99 p/m", wp("casa", lang, r)),
            ("agents", "AI-agents", "Een AI-medewerker die telefoon, chat en WhatsApp beantwoordt en afspraken inplant. Dag en nacht.", "Nieuw", call_mock(lang, "Jouw zaak", r)),
            ("custom", "Maatwerk", "Websites, webshops, merkidentiteit, dashboards en software. Ontworpen en gebouwd op maat, met een vaste prijs vooraf.", "Offerte", dash_mock(lang)),
        ]
        rl_h = "Zo werkt de stempelkaart."
        rl_p = ("Elke zaak krijgt een kaart in de eigen stijl: eigen kleuren, eigen stempel, eigen beloning. "
                "De kaart staat in de Wallet van je vaste gasten, zonder app.")
        steps = [("Scannen aan de toonbank", "Gasten scannen de QR-code bij de kassa. Binnen enkele seconden staat de kaart in Apple of Google Wallet."),
                 ("Sparen bij elk bezoek", "Het team scant de pas. De stempel verschijnt direct op de telefoon van de gast."),
                 ("Belonen en terugzien", "Is de kaart vol, dan krijgt de gast automatisch een melding. De beloning wordt met één scan verzilverd.")]
        kl_h, kl_p, kl_b = "Klanten", "Zaken met karakter, met een stempelkaart die volledig in hun eigen stijl is ontworpen.", "Alle klanten"
        pr_h, pr_p, pr_b = "Heldere prijzen.", "De stempelkaart begint bij €34,99 per maand en is maandelijks opzegbaar. Jaarlijks betalen bespaart tot 17%. Maatwerk en AI-agents prijzen we per project.", "Bekijk de pakketten"
    else:
        h1 = "The tools behind good businesses."
        lead = "OnePlume is a studio from Leiden. We build loyalty cards, AI customer service, websites, brand identities and software that help businesses grow."
        b1, b2, note = "Get in touch", "See our clients", "From Leiden, for all of the Netherlands."
        rows = [
            ("stamp", "Stamp card", "A digital stamp card and gift cards in Apple and Google Wallet. Customers collect without an app and come back more often.", "From €34.99 / month", wp("casa", lang, r)),
            ("agents", "AI agents", "AI staff that answer your phone, chat and WhatsApp and book appointments. Day and night.", "New", call_mock(lang, "Your business", r)),
            ("custom", "Custom work", "Websites, online shops, brand identity, dashboards and software. Designed and built to measure, with a fixed price up front.", "Quote", dash_mock(lang)),
        ]
        rl_h = "How the stamp card works."
        rl_p = ("Every business gets a card in its own style: its own colours, its own stamp, its own reward. "
                "The card lives in your regulars' Wallet, no app needed.")
        steps = [("Scan at the counter", "Guests scan the QR code at the till. Within seconds the card is in Apple or Google Wallet."),
                 ("Collect on every visit", "The team scans the pass. The stamp appears on the guest's phone right away."),
                 ("Reward and return", "When the card is full, the guest gets a notification automatically. The reward is redeemed with one scan.")]
        kl_h, kl_p, kl_b = "Clients", "Businesses with character, each with a stamp card designed entirely in their own style.", "All clients"
        pr_h, pr_p, pr_b = "Clear pricing.", "The stamp card starts at €34.99 a month and you can cancel monthly. Paying yearly saves up to 17%. Custom work and AI agents are priced per project.", "See the plans"

    ix = "".join(
        f'<a class="ix" href="{href(lang, k)}"><span class="ix-name">{n}</span>'
        f'<span class="ix-meta"><p>{d}</p><span class="ix-tag">{tg}</span><span class="ix-arrow">{ARROW}</span></span>'
        f'<span class="ix-peek" aria-hidden="true">{m}</span></a>' for k, n, d, tg, m in rows)
    st = "".join(f'<div><b>{i}</b><span><h3>{a}</h3><p>{b}</p></span></div>' for i, (a, b) in enumerate(steps, 1))
    photos = [("casa", "casa-focaccia.jpg"), ("exc", "exc-teapot.jpg"), ("suki", "suki-bar.jpg")]
    cs = "".join(f'<a class="case" href="{href(lang, "work", "#" + k)}"><div class="case-img"><img src="{r}images/clients/{f}" alt="{escape(CLIENTS[k]["name"])}" loading="lazy"></div>'
                 f'<div class="case-cap"><div><h3>{escape(CLIENTS[k]["short"])}</h3><p>{escape(CLIENTS[k]["reward"])} · {CLIENTS[k]["total"]} {"stempels" if lang == "nl" else "stamps"}</p></div></div></a>'
                 for k, f in photos)

    body = f'''{showreel(lang, r)}
{band(lang, r)}
<section id="tools" class="sec-tight"><div class="wrap"><div class="index">{ix}</div></div></section>
<section id="showcase" class="sec"><div class="wrap">
  {stage(lang, r)}
  <div class="real-txt"><div><h2 class="h-l">{rl_h}</h2><p class="lead">{rl_p}</p></div><div class="steps-inline">{st}</div></div>
</div></section>
<section class="sec" style="padding-top:0"><div class="wrap">
  <div class="sec-head split"><h2 class="h-l">{kl_h}</h2><p class="lead">{kl_p}</p></div>
  <div class="work work3">{cs}</div>
  <p style="margin-top:36px"><a class="btn btn-line" href="{href(lang, "work")}">{kl_b} {ARROW}</a></p>
</div></section>
<section id="prijzen" class="sec soft"><div class="wrap split">
  <h2 class="h-l">{pr_h}</h2>
  <div><p class="lead" style="margin-top:0">{pr_p}</p><p style="margin-top:26px"><a class="btn" href="{href(lang, "stamp", "#prijzen")}">{pr_b} {ARROW}</a></p></div>
</div></section>
{cta_band(lang)}'''
    if lang == "nl":
        return page(lang, "home", "OnePlume · Stempelkaarten, AI-agents en software voor ondernemers",
                    "OnePlume bouwt digitale stempelkaarten en cadeaubonnen, AI-klantenservice en websites en software op maat voor ondernemers.", body)
    return page(lang, "home", "OnePlume · Stamp cards, AI agents and software for businesses",
                "OnePlume builds digital stamp cards and gift cards, AI customer service, and custom websites and software for businesses.", body)


PLANS = {
 "nl": [
  ("basic", "Basic", "€34,99", "€349", "Altijd maandelijks opzegbaar", "€29,08 per maand · bespaar €71", "De digitale stempelkaart om klanten te binden.",
   ["Digitale stempelkaart in Apple & Google Wallet", "Onbeperkt aantal klanten", "Eigen huisstijl & beloningen", "Dashboard & statistieken", "Meerdere vestigingen mogelijk"], False),
  ("premium", "Premium", "€44,99", "€449", "Altijd maandelijks opzegbaar", "€37,42 per maand · bespaar €91", "Alles van Basic, met meer bereik en support.",
   ["Alles van Basic", "Locatiemeldingen: klanten krijgen bericht als ze in de buurt zijn", "Klantinzichten: wie zijn je klanten", "E-mail naar je klanten vanuit je dashboard (4x per maand)", "Prioriteit support"], True),
  ("premium_plus", "Premium Plus", "€59,99", "€599,88", "Altijd maandelijks opzegbaar", "€49,99 per maand · bespaar €120", "Alles van Premium, plus je eigen klantonderzoek.",
   ["Alles van Premium", "E-mail naar je klanten vanuit je dashboard (12x per maand)", "Klantonderzoek: stel je eigen enquête samen", "Klanten vullen hem in bij het aanmaken van hun kaart", "Uitgebreide statistieken en inzichten"], False),
 ],
 "en": [
  ("basic", "Basic", "€34.99", "€349", "Cancel any month", "€29.08 a month · save €71", "The digital stamp card that brings customers back.",
   ["Digital stamp card in Apple & Google Wallet", "Unlimited customers", "Your own branding & rewards", "Dashboard & statistics", "Multiple locations possible"], False),
  ("premium", "Premium", "€44.99", "€449", "Cancel any month", "€37.42 a month · save €91", "Everything in Basic, with more reach and support.",
   ["Everything in Basic", "Location alerts: customers get a message when they're nearby", "Customer insights: who your customers are", "Email your customers from your dashboard (4x a month)", "Priority support"], True),
  ("premium_plus", "Premium Plus", "€59.99", "€599.88", "Cancel any month", "€49.99 a month · save €120", "Everything in Premium, plus your own customer survey.",
   ["Everything in Premium", "Email your customers from your dashboard (12x a month)", "Customer survey: build your own questionnaire", "Customers fill it in when they create their card", "Extended statistics and insights"], False),
 ],
}


def plans_html(lang):
    r = root(lang)
    per_m, per_y = (" /maand", " /jaar") if lang == "nl" else (" /month", " /year")
    choose = "Kies" if lang == "nl" else "Choose"
    pop = "Populair" if lang == "nl" else "Popular"
    out = []
    for code, name, m, y, mnote, ynote, desc, feats, is_pop in PLANS[lang]:
        lis = "".join(f"<li>{escape(f)}</li>" for f in feats)
        out.append(f'''<article class="plan{" pop" if is_pop else ""}">
  <div class="plan-top"><h3>{name}</h3>{f'<span class="pill">{pop}</span>' if is_pop else ""}</div>
  <div><div class="price" data-m="{m}" data-y="{y}" data-mper="{per_m}" data-yper="{per_y}">{m}<small>{per_m}</small></div>
  <div class="price-note" data-m="{escape(mnote)}" data-y="{escape(ynote)}">{escape(mnote)}</div></div>
  <p class="muted" style="margin:0">{escape(desc)}</p>
  <ul>{lis}</ul>
  <a class="btn{"" if is_pop else " btn-line"}" href="{r}aanmelden.html?pakket={code}">{choose} {name}</a>
</article>''')
    if lang == "nl":
        tog = '<div class="cycle" role="group" aria-label="Betaalperiode"><button type="button" data-cycle="monthly" aria-pressed="true">Maandelijks</button><button type="button" data-cycle="yearly" aria-pressed="false">Jaarlijks<small>tot 17% korting</small></button></div>'
    else:
        tog = '<div class="cycle" role="group" aria-label="Billing period"><button type="button" data-cycle="monthly" aria-pressed="true">Monthly</button><button type="button" data-cycle="yearly" aria-pressed="false">Yearly<small>save up to 17%</small></button></div>'
    return tog + '<div class="plans">' + "".join(out) + "</div>"


def stamp(lang):
    r = root(lang)
    if lang == "nl":
        h1, lead = "Klanten komen vanzelf terug.", "De vertrouwde spaarkaart, maar dan in de Wallet op hun telefoon. Geen app, geen losse kaartjes. Ze scannen, sparen en komen weer langs."
        b1, b2 = "Start met je stempelkaart", "Hoe het werkt"
        steps_h = "Van ontwerp tot beloning."
        steps = [("Ontwerp je kaart", "Upload je logo, kies kleuren, achtergrond, stempelvorm en je eigen beloning. In een paar klikken klaar."),
                 ("Leg je QR-code neer", "Print je unieke QR-code en zet hem op de toonbank. Klanten scannen en hebben direct hun kaart."),
                 ("Klanten sparen", "De kaart staat in Apple Wallet of Google Wallet. Altijd bij de hand, nooit meer kwijt."),
                 ("Stempelen en belonen", "Je scant de klant en geeft een stempel. Kaart vol? Dan reik je de beloning uit. Alles wordt bijgehouden.")]
        gift_k, gift_h, gift_p = "Nieuw in je dashboard", "Cadeaubonnen, net zo makkelijk.", \
            "Verkoop digitale cadeaubonnen die in de Wallet staan, met het saldo altijd zichtbaar. Je scant ze af met dezelfde scanner als de stempelkaart, ook bij gedeeltelijk gebruik."
        gifts = [("In de Wallet", "De bon staat in Apple of Google Wallet met het actuele saldo."),
                 ("Mailen of doorsturen", "Wij mailen de bon naar de koper, of rechtstreeks naar wie hem krijgt."),
                 ("Deels afschrijven", "Klanten besteden het saldo in meerdere bezoeken. Een vergissing draai je terug."),
                 ("Overzicht en export", "Zie wat er verkocht en gebruikt is, en download het als CSV voor je boekhouding.")]
        feat_h = "Wat er allemaal in zit."
        feats = [("Volledig in je huisstijl", "", "Je logo, je kleuren, je beloning. De kaart past bij jouw zaak."),
                 ("Locatiemeldingen", "Premium", "Klanten krijgen een melding als ze in de buurt van je zaak zijn."),
                 ("Inzicht in je klanten", "", "Zie wie je vaste klanten zijn, hoeveel ze sparen en wanneer ze komen."),
                 ("Meerdere vestigingen", "", "Beheer al je locaties vanuit één dashboard, met gedeelde of aparte kaarten."),
                 ("Scanapp voor personeel", "", "Je team stempelt met een simpele scanapp op tablet of telefoon."),
                 ("E-mail naar je klanten", "Premium", "Stuur je klanten een bericht, rechtstreeks vanuit je dashboard.")]
        pr_h, pr_p = "Kies je pakket.", "Maandelijks opzegbaar. Jaarlijks betalen bespaart tot 17%."
        title, desc = "Digitale stempelkaart en cadeaubonnen · OnePlume", "Digitale stempelkaart en cadeaubonnen in Apple en Google Wallet. Geen app nodig. Vanaf €34,99 per maand, maandelijks opzegbaar."
        gm = gift_mock(lang)
    else:
        h1, lead = "Customers come back on their own.", "The familiar loyalty card, now in the Wallet on their phone. No app, no paper cards. They scan, collect and come back."
        b1, b2 = "Start your stamp card", "How it works"
        steps_h = "From design to reward."
        steps = [("Design your card", "Upload your logo, pick colours, background, stamp shape and your own reward. Done in a few clicks."),
                 ("Put out your QR code", "Print your unique QR code and place it on the counter. Customers scan and have their card right away."),
                 ("Customers collect", "The card lives in Apple Wallet or Google Wallet. Always at hand, never lost."),
                 ("Stamp and reward", "Scan the customer and add a stamp. Card full? Hand out the reward. Everything is tracked.")]
        gift_k, gift_h, gift_p = "New in your dashboard", "Gift cards, just as easy.", \
            "Sell digital gift cards that live in the Wallet, with the balance always visible. Redeem them with the same scanner as the stamp card, including partial use."
        gifts = [("In the Wallet", "The card sits in Apple or Google Wallet with its current balance."),
                 ("Email or forward", "We email the card to the buyer, or straight to the person receiving it."),
                 ("Partial redemption", "Customers spend the balance over several visits. Mistakes can be reversed."),
                 ("Overview and export", "See what was sold and used, and download it as CSV for your accounts.")]
        feat_h = "What's included."
        feats = [("Fully in your branding", "", "Your logo, your colours, your reward. The card fits your business."),
                 ("Location alerts", "Premium", "Customers get a notification when they're near your shop."),
                 ("Know your customers", "", "See who your regulars are, how much they collect and when they visit."),
                 ("Multiple locations", "", "Manage every location from one dashboard, with shared or separate cards."),
                 ("Scan app for staff", "", "Your team adds stamps with a simple scan app on tablet or phone."),
                 ("Email your customers", "Premium", "Send your customers a message straight from your dashboard.")]
        pr_h, pr_p = "Choose your plan.", "Cancel any month. Paying yearly saves up to 17%."
        title, desc = "Digital stamp card and gift cards · OnePlume", "Digital stamp cards and gift cards in Apple and Google Wallet. No app needed. From €34.99 a month, cancel any month."
        gm = gift_mock(lang)

    st = "".join(f'<div class="card"><div class="step-n">{i}</div><h3>{a}</h3><p>{b}</p></div>' for i, (a, b) in enumerate(steps, 1))
    gf = "".join(f'<div><h3>{a}</h3><p>{b}</p></div>' for a, b in gifts)
    ft = "".join(f'<div><h3>{a}{f" <span class=\"pill\">{p}</span>" if p else ""}</h3><p>{b}</p></div>' for a, p, b in feats)
    body = f'''<section class="hero"><div class="wrap split">
  <div><h1 class="h-l">{h1}</h1><p class="lead">{lead}</p>
  <div class="hero-row"><a class="btn" href="#prijzen">{b1} {ARROW}</a><a class="btn btn-line" href="#hoe">{b2}</a></div></div>
  {phone(lang, r)}
</div></section>
<section id="hoe" class="sec" style="padding-top:clamp(40px,5vw,72px)"><div class="wrap">
  <h2 class="h-m" style="margin-bottom:36px">{steps_h}</h2>
  <div class="grid-2" style="grid-template-columns:repeat(auto-fit,minmax(240px,1fr))">{st}</div>
</div></section>
<section id="cadeaubonnen" class="sec-tight soft"><div class="wrap gift-row">
  <div><h2 class="h-m">{gift_h}</h2><p class="muted" style="margin:10px 0 0">{gift_p}</p></div>
  <ul class="gift-pts">{"".join(f"<li>{a}</li>" for a, b in gifts[:3])}</ul>
</div></section>
<section class="sec"><div class="wrap"><h2 class="h-m" style="margin-bottom:30px">{feat_h}</h2><div class="feat">{ft}</div></div></section>
<section id="prijzen" class="sec" style="padding-top:0"><div class="wrap">
  <div class="sec-head split"><h2 class="h-l">{pr_h}</h2><p class="lead">{pr_p}</p></div>
  {plans_html(lang)}
</div></section>
{cta_band(lang)}'''
    return page(lang, "stamp", title, desc, body)


def agents(lang):
    r = root(lang)
    if lang == "nl":
        h1, lead = "Een medewerker die altijd opneemt.", ("Een AI-agent die je telefoon, chat en WhatsApp beantwoordt in de stem en toon van jouw zaak. "
                   "Hij beantwoordt vragen, plant afspraken in en geeft door wat jij moet weten.")
        b1, note = "Vraag een demo aan", "We bellen je terug met een demo voor jouw zaak."
        what_h = "Wat de agent voor je doet."
        what = [("Neemt op, dag en nacht", "Geen gemiste oproepen meer, ook niet tijdens drukte, na sluitingstijd of in het weekend."),
                ("Plant afspraken in", "Kijkt in je agenda, stelt tijden voor en zet de afspraak vast."),
                ("Kent je zaak", "Openingstijden, prijzen, menukaart of behandelingen. Hij weet wat jij hem leert."),
                ("Spreekt je klant", "Nederlands, Engels en andere talen, in een stem die bij je merk past."),
                ("Weet wanneer hij doorverbindt", "Bij klachten of lastige vragen stuurt hij het gesprek naar jou of je team."),
                ("Jij houdt overzicht", "Elk gesprek staat met een korte samenvatting in je dashboard.")]
        how_h = "Zo zetten we het op."
        how = [("Kennismaking", "We lopen samen door de vragen die je elke dag krijgt."),
               ("Inrichten", "We leren de agent je zaak, kiezen een stem en koppelen je agenda."),
               ("Testen", "Je belt zelf met de agent en we schaven tot hij klinkt zoals jij wilt."),
               ("Live", "Je zet je nummer door. Wij blijven meekijken en bijsturen.")]
        fit_h = "Voor wie?"
        fit = "Salons, restaurants, praktijken, garages, winkels en dienstverleners. Overal waar de telefoon gaat terwijl je met een klant bezig bent."
        title, desc = "AI-klantenservice en stemagents · OnePlume", "Een AI-agent die je telefoon, chat en WhatsApp beantwoordt, afspraken inplant en vragen over je zaak beantwoordt. Vraag een demo aan."
        pr = "De prijs hangt af van het aantal gesprekken en koppelingen. Je krijgt vooraf een vaste offerte."
    else:
        h1, lead = "Staff that always picks up.", ("An AI agent that answers your phone, chat and WhatsApp in the voice and tone of your business. "
                   "It answers questions, books appointments and passes on what you need to know.")
        b1, note = "Request a demo", "We'll call you back with a demo for your business."
        what_h = "What the agent does for you."
        what = [("Picks up, day and night", "No more missed calls, not during rush hour, after closing or at the weekend."),
                ("Books appointments", "Checks your calendar, suggests times and confirms the booking."),
                ("Knows your business", "Opening hours, prices, menu or treatments. It knows what you teach it."),
                ("Speaks your customer's language", "Dutch, English and other languages, in a voice that fits your brand."),
                ("Knows when to hand over", "Complaints or tricky questions go straight to you or your team."),
                ("You stay in control", "Every conversation shows up in your dashboard with a short summary.")]
        how_h = "How we set it up."
        how = [("Intro call", "We go through the questions you get every day."),
               ("Set-up", "We teach the agent your business, choose a voice and connect your calendar."),
               ("Testing", "You call the agent yourself and we refine it until it sounds right."),
               ("Live", "You forward your number. We keep monitoring and improving.")]
        fit_h = "Who is it for?"
        fit = "Salons, restaurants, clinics, garages, shops and service businesses. Anywhere the phone rings while you're busy with a customer."
        title, desc = "AI customer service and voice agents · OnePlume", "An AI agent that answers your phone, chat and WhatsApp, books appointments and answers questions about your business. Request a demo."
        pr = "Pricing depends on the number of conversations and integrations. You get a fixed quote up front."
    wh = "".join(f'<div><h3>{a}</h3><p>{b}</p></div>' for a, b in what)
    hw = "".join(f'<div class="card"><div class="step-n">{i}</div><h3>{a}</h3><p>{b}</p></div>' for i, (a, b) in enumerate(how, 1))
    body = f'''<section class="hero"><div class="wrap split">
  <div><h1 class="h-l">{h1}</h1><p class="lead">{lead}</p>
  <div class="hero-row"><a class="btn" href="{href(lang, "contact", "?onderwerp=agent")}">{b1} {ARROW}</a></div><p class="muted" style="font-size:14px;margin-top:14px">{note}</p></div>
  <figure class="panel" style="min-height:540px;background:var(--ink)"><div class="panel-center">{call_mock(lang, "Jouw zaak" if lang == "nl" else "Your business", r)}</div></figure>
</div></section>
<section class="sec" style="padding-top:clamp(40px,5vw,72px)"><div class="wrap"><h2 class="h-m" style="margin-bottom:30px">{what_h}</h2><div class="feat">{wh}</div></div></section>
<section class="sec soft"><div class="wrap"><h2 class="h-m" style="margin-bottom:36px">{how_h}</h2>
  <div class="grid-2" style="grid-template-columns:repeat(auto-fit,minmax(240px,1fr))">{hw}</div></div></section>
<section class="sec"><div class="wrap split"><h2 class="h-l">{fit_h}</h2><div><p class="lead" style="margin-top:0">{fit}</p><p class="muted">{pr}</p></div></div></section>
{cta_band(lang)}'''
    return page(lang, "agents", title, desc, body)


def custom(lang):
    r = root(lang)
    nl = lang == "nl"
    if nl:
        h1 = "Websites, software en merken op maat."
        lead = "Alles wat je zaak online nodig heeft, onder één dak. We ontwerpen en bouwen alles zelf, zonder standaard templates, en blijven je vaste aanspreekpunt na de livegang."
        b1, b2 = "Vraag een offerte aan", "Bekijk wat we maken"
        what_h = "Wat we maken."
        items = [
            ("web", "Websites", "Een professionele website die past bij je merk en nieuwe klanten oplevert. Wij regelen alles, van ontwerp tot livegang.",
             ["Ontwerp op maat in jouw huisstijl", "Snel, mobielvriendelijk en vindbaar in Google", "Domein, hosting, beveiliging en onderhoud geregeld", "Teksten en foto's zelf aanpassen"], "web-arland.jpg"),
            ("shop", "Webshops", "Een webshop die net zo verzorgd is als je winkel. Overzichtelijk voor je klanten en eenvoudig te beheren.",
             ["Producten, voorraad en bestellingen", "iDEAL, creditcard en Apple Pay", "Koppeling met je stempelkaart"], None),
            ("brand", "Merkidentiteit", "Een herkenbaar merk met een logo, kleuren en typografie die overal kloppen, van je gevel tot je stempelkaart.",
             ["Logo en beeldmerk", "Kleuren en typografie", "Huisstijlgids voor alles"], None),
            ("dash", "Dashboards", "Al je cijfers op één scherm: omzet, klanten, planning of voorraad. Live en overzichtelijk.",
             ["Omzet en klanten in één blik", "Planning per team of medewerker", "Op telefoon en laptop"], "dash-helder.jpg"),
            ("software", "Software op maat", "Interne tools, klantportalen en apps die precies doen wat jouw zaak nodig heeft.",
             ["Klantportalen en apps", "Planning en administratie", "Gebouwd rond jouw werkwijze"], "software-portal.jpg"),
            ("auto", "Koppelingen & automatisering", "Systemen die met elkaar praten, zodat je minder overtypt en minder mist.",
             ["Koppelingen met je kassa of boekhouding", "Automatische mails en herinneringen", "Minder handwerk"], None),
        ]
        work_h, how_h = "Recent werk.", "Zo werken we."
        work = [("web-arland.jpg", "Arland Group", "Website · bouwbedrijf"), ("web-vdberg.jpg", "Van der Berg Advocaten", "Website · advocatenkantoor"),
                ("dash-helder.jpg", "Dashboard op maat", "Voorbeeld · schoonmaakbedrijf")]
        how = [("Kennismaking", "We horen wat je wilt bereiken en kijken mee naar hoe je nu werkt."),
               ("Offerte", "Je krijgt een helder voorstel met een vaste prijs en planning."),
               ("Ontwerp en bouw", "We bouwen in korte stappen en laten je tussendoor alles zien."),
               ("Live en onderhoud", "We zetten het live en blijven beschikbaar voor updates en vragen.")]
        q = dict(h="Vraag een offerte aan.", p="Vertel kort wat je zoekt. Je krijgt binnen één werkdag een reactie, en daarna een voorstel met een vaste prijs.",
                 what="Wat wil je laten maken?", biz="Bedrijfsnaam", branche="Branche", name="Naam", email="E-mail", phone="Telefoonnummer",
                 site="Huidige website (als je die hebt)", when="Wanneer wil je live?", when_opts=["Zo snel mogelijk", "Binnen 1 maand", "Binnen 3 maanden", "Geen haast"],
                 budget="Budget (optioneel)", budget_opts=["Weet ik nog niet", "Tot € 1.000", "€ 1.000 tot € 3.000", "€ 3.000 tot € 7.500", "Meer dan € 7.500"],
                 msg="Vertel over je project", send="Verstuur aanvraag", ok="Je mailprogramma opent nu met je aanvraag. Verstuur hem daar om het af te ronden.",
                 err="Vul je naam, e-mail, telefoonnummer en een korte omschrijving in.")
        title, desc = "Websites, software en merkidentiteit op maat · OnePlume", "Websites, webshops, merkidentiteit, dashboards en software op maat voor ondernemers. Vraag direct een offerte aan."
    else:
        h1 = "Websites, software and brands, made to measure."
        lead = "Everything your business needs online, under one roof. We design and build it all ourselves, without stock templates, and remain your point of contact after launch."
        b1, b2 = "Request a quote", "See what we make"
        what_h = "What we make."
        items = [
            ("web", "Websites", "A professional website that fits your brand and brings in new customers. We handle everything, from design to launch.",
             ["Custom design in your branding", "Fast, mobile-friendly and findable on Google", "Domain, hosting, security and maintenance sorted", "Edit texts and photos yourself"], "web-arland.jpg"),
            ("shop", "Online shops", "An online shop as polished as your store. Clear for your customers and easy to manage.",
             ["Products, stock and orders", "iDEAL, credit card and Apple Pay", "Linked to your stamp card"], None),
            ("brand", "Brand identity", "A recognisable brand with a logo, colours and typography that fit everywhere, from your shopfront to your stamp card.",
             ["Logo and mark", "Colours and typography", "Brand guide for everything"], None),
            ("dash", "Dashboards", "All your numbers on one screen: revenue, customers, schedules or stock. Live and clear.",
             ["Revenue and customers at a glance", "Schedules per team or employee", "On phone and laptop"], "dash-helder.jpg"),
            ("software", "Custom software", "Internal tools, customer portals and apps that do exactly what your business needs.",
             ["Customer portals and apps", "Scheduling and admin", "Built around how you work"], "software-portal.jpg"),
            ("auto", "Integrations & automation", "Systems that talk to each other, so you retype less and miss less.",
             ["Links with your till or accounting", "Automatic emails and reminders", "Less manual work"], None),
        ]
        work_h, how_h = "Recent work.", "How we work."
        work = [("web-arland.jpg", "Arland Group", "Website · construction"), ("web-vdberg.jpg", "Van der Berg Advocaten", "Website · law firm"),
                ("dash-helder.jpg", "Custom dashboard", "Example · cleaning company")]
        how = [("Intro", "We listen to what you want to achieve and look at how you work today."),
               ("Quote", "You get a clear proposal with a fixed price and timeline."),
               ("Design and build", "We build in short steps and show you everything along the way."),
               ("Live and support", "We launch it and stay available for updates and questions.")]
        q = dict(h="Request a quote.", p="Tell us briefly what you need. You'll hear back within one working day, followed by a proposal with a fixed price.",
                 what="What would you like us to make?", biz="Business name", branche="Industry", name="Name", email="Email", phone="Phone",
                 site="Current website (if you have one)", when="When do you want to go live?", when_opts=["As soon as possible", "Within 1 month", "Within 3 months", "No rush"],
                 budget="Budget (optional)", budget_opts=["Not sure yet", "Up to €1,000", "€1,000 to €3,000", "€3,000 to €7,500", "More than €7,500"],
                 msg="Tell us about your project", send="Send request", ok="Your email app is opening with your request. Send it there to finish.",
                 err="Please fill in your name, email, phone number and a short description.")
        title, desc = "Custom websites, software and brand identity · OnePlume", "Custom websites, online shops, brand identity, dashboards and software for businesses. Request a quote right away."

    def visual(k, img):
        if img:
            pos = ' style="object-position:left top"' if img.startswith("dash") else (' style="object-position:center"' if img.startswith("software") else "")
            return f'<div class="pg-img"><img src="{r}images/clients/{img}" alt=""{pos} loading="lazy"></div>'
        if k == "shop":
            prods = "".join(f'<div class="ps-p"><i style="background:{c}"></i><b>{n}</b><span>{pr}</span></div>' for c, n, pr in
                            [("#d9cdb8", "Linnen blouse", "€ 79"), ("#2f4a3a", "Wollen jas", "€ 189"), ("#c9a45c", "Leren tas", "€ 129")])
            inner = (f'<div class="ps"><div class="ps-bar"><b>MAISON</b><span>{"Winkelmand (2)" if nl else "Cart (2)"}</span></div>'
                     f'<div class="ps-grid">{prods}</div><div class="ps-btn">{"Afrekenen met iDEAL" if nl else "Check out with iDEAL"}</div></div>')
            return f'<div class="pg-img pg-mock" style="background:#efe9df">{inner}</div>'
        if k == "brand":
            return ('<div class="pg-img pg-mock pg-brand"><span class="pb-aa">Aa</span><div class="pb-sw">'
                    '<i style="background:#f4efe6"></i><i style="background:#c9a45c"></i><i style="background:#d6ff7a"></i><i style="background:#2f4a3a"></i></div>'
                    '<span class="pb-l">Logo · Kleur · Typografie</span></div>')
        if k == "software":
            rows = "".join(f'<div class="pa-r"><i></i><div><b>{t}</b><span>{d}</span></div><em>{st}</em></div>' for t, d, st in
                           ([("Afspraak bevestigd", "Vandaag 14:30", "Nieuw"), ("Factuur betaald", "€ 245,00", "Klaar"), ("Offerte verstuurd", "Klant De Linde", "Open")] if nl else
                            [("Appointment confirmed", "Today 14:30", "New"), ("Invoice paid", "€245.00", "Done"), ("Quote sent", "Client De Linde", "Open")]))
            inner = f'<div class="pa"><div class="pa-top"><b>{"Klantportaal" if nl else "Client portal"}</b><span></span></div>{rows}</div>'
            return f'<div class="pg-img pg-mock" style="background:var(--neon)">{inner}</div>'
        if k == "auto":
            nodes = (["Kassa", "OnePlume", "Boekhouding"] if nl else ["Till", "OnePlume", "Accounting"])
            return (f'<div class="pg-img pg-mock pg-flow"><div class="pf"><span>{nodes[0]}</span><i></i><span class="hub">{nodes[1]}</span><i></i><span>{nodes[2]}</span></div>'
                    f'<div class="pf pf2"><span>{"Agenda" if nl else "Calendar"}</span><i></i><span>{"Mail" if nl else "Email"}</span><i></i><span>{"Stempelkaart" if nl else "Stamp card"}</span></div></div>')
        return '<div class="pg-img"></div>'

    tag = "Offerte aanvragen" if nl else "Request a quote"
    cards = "".join(
        f'<a class="pg" id="{k}" href="#offerte" data-want="{k}">{visual(k, img)}<h3>{escape(t)}</h3><p>{escape(d)}</p>'
        f'<span class="pg-tags">{"".join(f"<span>{escape(x)}</span>" for x in bl[:3])}</span></a>'
        for k, t, d, bl, img in items)
    wk = "".join(f'<figure class="wk"><div class="wk-img"><img src="{r}images/clients/{i}" alt="{escape(n)}" loading="lazy"></div><figcaption><b>{escape(n)}</b><span>{escape(m)}</span></figcaption></figure>' for i, n, m in work)
    hw = "".join(f'<div class="card"><div class="step-n">{i}</div><h3>{a}</h3><p>{b}</p></div>' for i, (a, b) in enumerate(how, 1))
    chips = "".join(f'<label><input type="checkbox" name="what" value="{k}" data-label="{escape(t)}"><span>{escape(t)}</span></label>' for k, t, *_ in items)
    when = "".join(f"<option>{escape(o)}</option>" for o in q["when_opts"])
    bud = "".join(f"<option>{escape(o)}</option>" for o in q["budget_opts"])
    form = f'''<form class="form card qform" id="quoteForm" novalidate data-ok="{escape(q["ok"])}" data-err="{escape(q["err"])}" data-subject="{"Offerteaanvraag via oneplume.nl" if nl else "Quote request via oneplume.nl"}">
  <fieldset class="field" style="border:0;padding:0;margin:0"><legend style="font-size:14px;font-weight:600;margin-bottom:8px">{q["what"]}</legend><div class="chips">{chips}</div></fieldset>
  <div class="grid-2" style="gap:16px">
    <div class="field"><label for="q-name">{q["name"]}</label><input id="q-name" name="name" autocomplete="name" required></div>
    <div class="field"><label for="q-biz">{q["biz"]}</label><input id="q-biz" name="business" autocomplete="organization"></div>
    <div class="field"><label for="q-email">{q["email"]}</label><input id="q-email" name="email" type="email" autocomplete="email" required></div>
    <div class="field"><label for="q-phone">{q["phone"]}</label><input id="q-phone" name="phone" type="tel" autocomplete="tel" required></div>
    <div class="field"><label for="q-br">{q["branche"]}</label><input id="q-br" name="branche"></div>
    <div class="field"><label for="q-site">{q["site"]}</label><input id="q-site" name="site" type="url" inputmode="url" placeholder="https://"></div>
    <div class="field"><label for="q-when">{q["when"]}</label><select id="q-when" name="when">{when}</select></div>
    <div class="field"><label for="q-bud">{q["budget"]}</label><select id="q-bud" name="budget">{bud}</select></div>
  </div>
  <div class="field"><label for="q-msg">{q["msg"]}</label><textarea id="q-msg" name="message" required></textarea></div>
  <input class="hp" type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
  <div class="form-msg" role="status" aria-live="polite"></div>
  <button class="btn" type="submit">{q["send"]} {ARROW}</button>
</form>'''
    body = f'''<section class="hero"><div class="wrap">
  <h1 class="h-l" style="max-width:15ch">{h1}</h1><p class="lead">{lead}</p>
  <div class="hero-row"><a class="btn" href="#offerte">{b1} {ARROW}</a><a class="btn btn-line" href="#wat">{b2}</a></div>
</div></section>
<section id="wat" class="dark-sec"><div class="wrap"><h2 class="h-m" style="margin-bottom:34px">{what_h}</h2><div class="pgs">{cards}</div></div></section>
<section class="sec"><div class="wrap"><h2 class="h-m" style="margin-bottom:36px">{how_h}</h2>
  <div class="grid-2" style="grid-template-columns:repeat(auto-fit,minmax(240px,1fr))">{hw}</div></div></section>
<section id="offerte" class="sec soft" style="scroll-margin-top:80px"><div class="wrap split" style="align-items:start">
  <div><h2 class="h-l">{q["h"]}</h2><p class="lead">{q["p"]}</p><p class="muted" style="margin-top:28px">{"Liever direct mailen?" if nl else "Prefer email?"}<br><a href="mailto:info@oneplume.nl" style="font:600 22px var(--display);color:var(--ink)">info@oneplume.nl</a></p></div>
  {form}
</div></section>'''
    return page(lang, "custom", title, desc, body)


STORIES = {
 "nl": {
  "casa": ("Italiaanse delicatessenzaak aan de Singel in Amsterdam. Klanten sparen voor een gratis focaccia, met de gouden David-kop uit hun logo als stempel.", ["Stempelkaart", "Eigen stempel", "Apple & Google Wallet"], ("casa-focaccia.jpg", "casa-pass.jpg")),
  "suki": ("Een matchabar met een eigen stijl, tot in de stempelkaart. Elke stempel is een matchaglas in hun bonsaiboom. Na zeven glazen is de matcha gratis.", ["Stempelkaart", "Eigen stempelafbeelding", "Apple & Google Wallet"], ("suki-bar.jpg", "suki-box.jpg")),
  "exc": ("Premium thee en meer. Een rustige, chique kaart in salie en wit, met hun eigen embleem als stempel.", ["Stempelkaart", "Eigen huisstijl", "Apple & Google Wallet"], ("exc-teapot.jpg", "exc-scoop.jpg")),
 },
 "en": {
  "casa": ("Italian delicatessen on the Singel in Amsterdam. Customers collect towards a free focaccia, with the golden David head from their logo as the stamp.", ["Stamp card", "Custom stamp", "Apple & Google Wallet"], ("casa-focaccia.jpg", "casa-pass.jpg")),
  "suki": ("A matcha bar with its own style, right down to the stamp card. Every stamp is a matcha glass in their bonsai tree. After seven glasses the matcha is free.", ["Stamp card", "Custom stamp image", "Apple & Google Wallet"], ("suki-bar.jpg", "suki-box.jpg")),
  "exc": ("Premium tea and more. A calm, elegant card in sage and white, with their own emblem as the stamp.", ["Stamp card", "Own branding", "Apple & Google Wallet"], ("exc-teapot.jpg", "exc-scoop.jpg")),
 },
}


def work(lang):
    r = root(lang)
    if lang == "nl":
        h1, lead, b1 = "Klanten.", "Elke zaak heeft een eigen stijl. Daarom ziet elke stempelkaart er anders uit: hun logo, hun kleuren, hun beloning.", "Maak er een voor jouw zaak"
    else:
        h1, lead, b1 = "Clients.", "Every business has its own style. So every stamp card looks different: their logo, their colours, their reward.", "Make one for your business"
    blocks = []
    for k in ["suki", "casa", "exc"]:
        text, tags, _ = STORIES[lang][k]
        c = CLIENTS[k]
        tg = "".join(f"<span>{escape(t)}</span>" for t in tags)
        blocks.append(f'''<article id="{k}" class="client-board">
  <div class="client-head"><h2>{escape(c["name"])}</h2><div><p>{escape(text)}</p><div class="client-tags" style="justify-content:flex-end">{tg}</div></div></div>
  {board(k, lang, r, on=True)}
</article>''')
    body = f'''<section class="hero" style="padding-bottom:0"><div class="wrap"><h1 class="h-xl">{h1}</h1><p class="lead">{lead}</p></div></section>
<section style="padding-bottom:40px"><div class="wrap">{"".join(blocks)}
<p style="margin-top:40px"><a class="btn" href="{href(lang, "contact", "?onderwerp=stempelkaart")}">{b1} {ARROW}</a></p></div></section>
{cta_band(lang)}'''
    t = "Klanten · OnePlume" if lang == "nl" else "Clients · OnePlume"
    d = ("Casa di David, Suki Matcha Club en EXCLUSIVITHEE sparen met een digitale stempelkaart van OnePlume." if lang == "nl"
         else "Casa di David, Suki Matcha Club and EXCLUSIVITHEE use a digital stamp card from OnePlume.")
    return page(lang, "work", t, d, body)


def about(lang):
    if lang == "nl":
        h1 = "Software voor de zaak om de hoek."
        p1 = ("OnePlume is opgericht door Omar Mojadidi in Leiden. Het begon met een digitale stempelkaart voor cafés en winkels, "
              "en groeide uit tot een kleine studio die alles bouwt wat een ondernemer nodig heeft om klanten te binden en tijd te besparen.")
        p2 = ("We werken vanuit één idee: goede software moet voelen alsof hij voor jouw zaak is gemaakt. "
              "Daarom houden we het persoonlijk, bouwen we in korte stappen en blijven we bereikbaar als het eenmaal draait.")
        vals = [("Persoonlijk", "Je spreekt de mensen die het bouwen, niet een helpdesk."),
                ("Helder", "Vaste prijzen, duidelijke afspraken, geen kleine lettertjes."),
                ("Zorgvuldig", "Je gegevens en die van je klanten blijven veilig en in Europa.")]
        title, desc = "Over OnePlume", "OnePlume is een softwarestudio uit Leiden die stempelkaarten, AI-agents en maatwerk bouwt voor ondernemers."
    else:
        h1 = "Software for the business around the corner."
        p1 = ("OnePlume was founded by Omar Mojadidi in Leiden. It started with a digital stamp card for cafés and shops, "
              "and grew into a small studio that builds what business owners need to keep customers and save time.")
        p2 = ("We work from one idea: good software should feel like it was made for your business. "
              "So we keep it personal, build in short steps and stay reachable once it's running.")
        vals = [("Personal", "You talk to the people who build it, not a helpdesk."),
                ("Clear", "Fixed prices, clear agreements, no small print."),
                ("Careful", "Your data and your customers' data stay safe and in Europe.")]
        title, desc = "About OnePlume", "OnePlume is a software studio from Leiden building stamp cards, AI agents and custom work for businesses."
    v = "".join(f'<div class="card"><h3>{a}</h3><p>{b}</p></div>' for a, b in vals)
    body = f'''<section class="hero"><div class="wrap"><h1 class="h-xl" style="max-width:16ch">{h1}</h1></div></section>
<section class="sec-tight" style="padding-top:0"><div class="wrap split" style="align-items:start">
  <p class="lead" style="margin:0;color:var(--ink)">{p1}</p><p class="lead" style="margin:0">{p2}</p>
</div></section>
<section class="sec"><div class="wrap"><div class="grid-3">{v}</div></div></section>
{cta_band(lang)}'''
    return page(lang, "about", title, desc, body)


def contact(lang):
    if lang == "nl":
        h1, lead = "Neem contact op.", "Vertel kort wat je zoekt. Je krijgt binnen één werkdag antwoord van een mens."
        L = dict(topic="Waar gaat het over?", name="Naam", biz="Bedrijf", email="E-mail", phone="Telefoon (optioneel)",
                 msg="Bericht", send="Verstuur bericht", direct="Liever direct mailen?",
                 ok="Je mailprogramma opent nu met je bericht. Verstuur het daar om het af te ronden.",
                 err="Vul je naam, e-mail en bericht in.")
        topics = [("stempelkaart", "Stempelkaart"), ("cadeaubonnen", "Cadeaubonnen"), ("agent", "AI-agent"),
                  ("maatwerk", "Website of software"), ("concept", "Een concept"), ("anders", "Iets anders")]
        title, desc = "Contact · OnePlume", "Neem contact op met OnePlume voor een stempelkaart, AI-agent of software op maat."
    else:
        h1, lead = "Get in touch.", "Tell us briefly what you're looking for. A person will reply within one working day."
        L = dict(topic="What is it about?", name="Name", biz="Business", email="Email", phone="Phone (optional)",
                 msg="Message", send="Send message", direct="Prefer to email directly?",
                 ok="Your email app is opening with your message. Send it there to finish.",
                 err="Please fill in your name, email and message.")
        topics = [("stempelkaart", "Stamp card"), ("cadeaubonnen", "Gift cards"), ("agent", "AI agent"),
                  ("maatwerk", "Website or software"), ("concept", "A concept"), ("anders", "Something else")]
        title, desc = "Contact · OnePlume", "Contact OnePlume about a stamp card, an AI agent or custom software."
    chips = "".join(f'<label><input type="checkbox" name="topic" value="{v}" data-label="{escape(n)}"><span>{escape(n)}</span></label>' for v, n in topics)
    body = f'''<section class="hero"><div class="wrap split" style="align-items:start">
  <div><h1 class="h-l">{h1}</h1><p class="lead">{lead}</p>
    <p style="margin-top:36px" class="muted">{L["direct"]}<br><a href="mailto:info@oneplume.nl" style="font:600 22px var(--display);color:var(--ink)">info@oneplume.nl</a></p></div>
  <form class="form card" id="contactForm" novalidate data-ok="{escape(L["ok"])}" data-err="{escape(L["err"])}">
    <fieldset style="border:0;padding:0;margin:0" class="field"><legend style="font-size:14px;font-weight:600;margin-bottom:8px">{L["topic"]}</legend><div class="chips">{chips}</div></fieldset>
    <div class="grid-2" style="gap:16px">
      <div class="field"><label for="cf-name">{L["name"]}</label><input id="cf-name" name="name" autocomplete="name" required></div>
      <div class="field"><label for="cf-biz">{L["biz"]}</label><input id="cf-biz" name="business" autocomplete="organization"></div>
      <div class="field"><label for="cf-email">{L["email"]}</label><input id="cf-email" name="email" type="email" autocomplete="email" required></div>
      <div class="field"><label for="cf-phone">{L["phone"]}</label><input id="cf-phone" name="phone" type="tel" autocomplete="tel"></div>
    </div>
    <div class="field"><label for="cf-msg">{L["msg"]}</label><textarea id="cf-msg" name="message" required></textarea></div>
    <input class="hp" type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
    <div class="form-msg" id="formMsg" role="status" aria-live="polite"></div>
    <button class="btn" type="submit">{L["send"]} {ARROW}</button>
  </form>
</div></section>'''
    return page(lang, "contact", title, desc, body)


BUILDERS = {"home": home, "stamp": stamp, "agents": agents, "custom": custom, "work": work, "about": about, "contact": contact}


def main():
    os.makedirs(os.path.join(ROOT, "en"), exist_ok=True)
    for lang in ("nl", "en"):
        for key, fn in BUILDERS.items():
            out = os.path.join(ROOT, FILES[key] if lang == "nl" else os.path.join("en", FILES[key]))
            with open(out, "w", encoding="utf-8") as f:
                f.write(fn(lang))
            print("wrote", os.path.relpath(out, ROOT))


if __name__ == "__main__":
    main()
