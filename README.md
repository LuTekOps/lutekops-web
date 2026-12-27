# lutekops.ch

Statische Website von LuTekOps, ausgeliefert über GitHub Pages (Custom Domain `lutekops.ch`, siehe `CNAME`).

- `index.html` – Startseite (LuTekOps), `picker/`, `kaboom/`, `neo/`, `zoe/` – je eine Seite pro Projekt
- `impressum/` – Impressum & Datenschutz, `404.html`
- Neues Projekt: eigene Seite anlegen, Zeile in der Projektliste der Startseite, Menüpunkt und «Weitere Projekte» in allen Seiten (DE und EN), `sitemap.xml`
- `en/` – englische Fassung, gleiche Ordnerstruktur wie Deutsch. Textänderungen immer in beiden Sprachen nachziehen; der Umschalter DE/EN im Header verlinkt jeweils die Gegenseite
- `en/{neo,zoe}/{privacy,terms,impressum}/` – werden aus dem englischen Abschnitt der deutschen Rechtsseiten erzeugt, nicht von Hand bearbeiten: `python3 scripts/build_en_legal.py` (auch nach jedem neuen Export der Rechtsseiten ausführen)
- `assets/site.css`, `assets/site.js` – Styles und kleine Effekte (keine externen Requests, strenge CSP)
- `assets/fonts/` – Space Grotesk, Inter, JetBrains Mono (SIL OFL, Lizenzen daneben)
- `assets/video/picker-tiktok-de.mp4` – Picker-Promo, 720p H.264, faststart

Lokal ansehen: `python3 -m http.server` und http://localhost:8000 öffnen.
