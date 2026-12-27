#!/usr/bin/env python3
"""Erzeugt en/{neo,zoe}/{privacy,terms,impressum}/ aus dem englischen Abschnitt
der zweisprachigen Rechtsseiten und ergänzt dort Sprachumschalter und hreflang.

Nach jeder Änderung an den Rechtsseiten ausführen: python3 scripts/build_en_legal.py
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://lutekops.ch"

APPS = {
    "neo": ("NEO", "Windows 11 AI agent"),
    "zoe": ("Zoe", "Android AI agent"),
}
DOCS = {
    "privacy": ("Privacy Policy", "privacy",
                "Privacy policy for {name} ({kind} by LuTekOps): local-first, zero backend, local data, external services, permissions and your rights under the Swiss FADP and GDPR."),
    "terms": ("Terms of Use &amp; Freeware License", "terms",
              "Terms of use, closed-source freeware license, minimum age 18+, EU AI Act and exclusion of liability for {name} ({kind} by LuTekOps)."),
    "impressum": ("Imprint &amp; Legal Notice", "imprint",
                  "Imprint, provider details and compact liability notice for {name} ({kind} by LuTekOps)."),
}


def hreflang(path):
    return (f'  <link rel="alternate" hreflang="de" href="{SITE}/{path}">\n'
            f'  <link rel="alternate" hreflang="en" href="{SITE}/en/{path}">\n'
            f'  <link rel="alternate" hreflang="x-default" href="{SITE}/{path}">\n')


def one(pattern, text, what):
    m = re.search(pattern, text, re.S)
    if not m:
        raise SystemExit(f"{what} nicht gefunden")
    return m


def patch_source(html, path):
    """Umschalter und hreflang in die zweisprachige Seite einsetzen (idempotent)."""
    if 'rel="alternate"' not in html:
        canon = one(r'  <link rel="canonical"[^\n]*\n', html, f"{path}: canonical")
        html = html[:canon.end()] + hreflang(path) + html[canon.end():]
    if 'class="lang"' not in html:
        nav = one(r'  </nav>\n(?=</header>)', html, f"{path}: Navigation")
        switch = ('  <div class="lang" role="group" aria-label="Sprache">'
                  '<a href="./" lang="de" hreflang="de" aria-label="Deutsch" aria-current="true">DE</a>'
                  f'<a href="../../en/{path}" lang="en" hreflang="en" aria-label="English">EN</a></div>\n')
        html = html[:nav.end()] + switch + html[nav.end():]
    return html


def build(app, doc, src):
    name, kind = APPS[app]
    title, kicker, desc = DOCS[doc]
    desc = desc.format(name=name, kind=kind)
    path = f"{app}/{doc}/"
    icon = one(r'  <link rel="icon"[^\n]*\n', src, f"{path}: Icon").group().replace("../../", "../../../")
    section = one(r'  <section id="en".*?</section>\n', src, f"{path}: englischer Abschnitt").group()
    # Querverweise auf die englischen Fassungen; sichtbare Adressen bleiben unverändert
    section = re.sub(rf'href="{SITE}/((?:neo|zoe)/[^"]*)">(?!https)', rf'href="{SITE}/en/\1">', section)
    page = lambda a: ' aria-current="page"' if a == app else ""
    cur = lambda d: ' aria-current="page"' if d == doc else ""
    return f'''<!doctype html>
<!-- Erzeugt von scripts/build_en_legal.py aus {path}index.html. Nicht von Hand bearbeiten. -->
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="referrer" content="strict-origin-when-cross-origin">
  <meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'self'; font-src 'self'; img-src 'self'; base-uri 'none'; form-action 'none'">
  <meta name="theme-color" content="#07040d">
  <title>{name} · {title} · LuTekOps</title>
  <meta name="description" content="{desc}">
  <link rel="canonical" href="{SITE}/en/{path}">
{hreflang(path)}  <meta property="og:url" content="{SITE}/en/{path}">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="LuTekOps">
  <meta property="og:locale" content="en_US">
  <meta property="og:title" content="{name} · {title} · LuTekOps">
  <meta property="og:description" content="{desc}">
{icon}  <link rel="apple-touch-icon" href="../../../apple-touch-icon.png">
  <link rel="stylesheet" href="../../../assets/site.css">
</head>
<body>
<div class="grain" aria-hidden="true"></div>

<header class="top">
  <a class="mini-brand" href="../../" aria-label="LuTekOps – Home"><img src="../../../assets/img/logo-round.webp" alt="" width="36" height="36"> <span>LuTekOps</span></a>
  <nav aria-label="Main navigation">
    <a href="../../">lutekops</a>
    <a class="pk" href="../../picker/">picker</a>
    <a class="kb" href="../../kaboom/">kaboom</a>
    <a class="ne" href="../../neo/"{page("neo")}>neo</a>
    <a class="zo" href="../../zoe/"{page("zoe")}>zoe</a>
    <a href="../../#contact">contact</a>
  </nav>
  <div class="lang" role="group" aria-label="Language"><a href="../../../{path}" lang="de" hreflang="de" aria-label="Deutsch">DE</a><a href="./" lang="en" hreflang="en" aria-label="English" aria-current="true">EN</a></div>
</header>

<main class="legal {one(r'<main class="legal (..)"', src, path).group(1)}">
  <p class="kicker">// {app} · {kicker}</p>
  <h1>{title} – {name}</h1>
  <nav class="legal-nav" aria-label="Legal documents">
    <div class="legal-lang">
      <a href="../../../{path}" lang="de" hreflang="de">Deutsch (verbindlich)</a>
    </div>
    <div class="legal-docs">
      <a href="../">← {name}</a> <a href="../privacy/"{cur("privacy")}>Privacy</a> <a href="../terms/"{cur("terms")}>Terms of Use</a> <a href="../impressum/"{cur("impressum")}>Imprint</a>
    </div>
  </nav>

{section}
  <p class="fine"><a href="#en">↑ Back to top</a> · <a href="../">← Back to {name}</a></p>
</main>

<footer>
  <img src="../../../assets/img/logo-round.webp" alt="" width="56" height="56" loading="lazy">
  <p>© 2026 LuTekOps · Made in Switzerland · <a href="../privacy/">Privacy</a> · <a href="../terms/">Terms of Use</a> · <a href="../impressum/">Imprint</a> · <a href="../../impressum/">LuTekOps Imprint</a></p>
  <p class="tiny">No cookies. No trackers. 100% static HTML &amp; CSS.</p>
</footer>
</body>
</html>
'''


for app in APPS:
    for doc in DOCS:
        path = f"{app}/{doc}/"
        source = ROOT / path / "index.html"
        html = patch_source(source.read_text(encoding="utf-8"), path)
        source.write_text(html, encoding="utf-8")
        target = ROOT / "en" / path / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(build(app, doc, html), encoding="utf-8")
        print(target.relative_to(ROOT))
