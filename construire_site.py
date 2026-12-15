#!/usr/bin/env python3
"""Construit tout le site : une page par fichier de albums/, plus la page d'accueil site/index.html.

Usage : python3 construire_site.py
"""
import glob, html, json, os
from construire import construire, ICI

def esc(s):
    return html.escape(str(s), quote=True)

ACCUEIL = """<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Guides d'écoute</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;600&family=Pirata+One&display=swap">
<style>
:root{--bg:#f3f2f2;--surface:#eae9e9;--ink:#201e1d;--accent:#ec3013;--accent-100:#fff2ef;--muted:#605d5d;--line:2px solid var(--ink)}
*{box-sizing:border-box;border-radius:0}
body{margin:0;background:var(--bg);color:var(--ink);font:400 16px/1.55 Archivo,system-ui,sans-serif}
h1,h2,h3{font-weight:600;margin:0}
header{border-bottom:var(--line);background:var(--surface)}
.wrap{max-width:1440px;margin:0 auto;padding:28px 32px}
.kicker{font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--accent);font-weight:600}
h1{font-family:"Pirata One","Archivo",serif;font-weight:400;font-size:58px;line-height:1.05;margin-top:6px;letter-spacing:.01em}
.sub{color:var(--muted);margin:8px 0 0}
.tools{display:flex;gap:12px;flex-wrap:wrap;margin-top:18px}
.tools input{font:inherit;padding:8px 12px;border:var(--line);background:#fff;min-width:260px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:28px}
.card{display:block;text-decoration:none;color:inherit;background:#fff;border:var(--line);transition:transform .15s}
.card:hover{transform:translateY(-3px)}
.card:hover .info{background:var(--accent-100)}
.card img{display:block;width:100%;aspect-ratio:1;object-fit:cover;border-bottom:var(--line)}
.info{padding:12px 14px}
.info b{display:block;font-weight:600;line-height:1.25}
.info span{color:var(--muted);font-size:14px}
.empty{color:var(--muted)}
footer{border-top:var(--line);font-size:12px;color:var(--muted)}
</style>
</head>
<body>
<header><div class="wrap">
<div class="kicker">Collection personnelle</div>
<h1>Guides d'écoute</h1>
<p class="sub">%%N%% album%%S%%. Cliquez sur une pochette pour ouvrir son guide.</p>
<div class="tools"><input id="q" type="search" placeholder="Rechercher un album ou un artiste" aria-label="Rechercher"></div>
</div></header>
<main class="wrap"><div class="grid" id="grid">
%%CARTES%%
</div><p class="empty" id="vide" hidden>Aucun album ne correspond.</p></main>
<footer><div class="wrap">Usage personnel. Paroles et annotations affichées depuis Genius, extraits depuis Apple Music et YouTube.</div></footer>
<script>
(function(){var q=document.getElementById('q'),cs=[].slice.call(document.querySelectorAll('.card')),v=document.getElementById('vide');
q.addEventListener('input',function(){var s=q.value.toLowerCase().trim(),k=0;cs.forEach(function(c){var ok=!s||c.dataset.k.indexOf(s)>-1;c.hidden=!ok;if(ok)k++;});v.hidden=k>0;});})();
</script>
</body>
</html>
"""

def main():
    albums = []
    for p in sorted(glob.glob(os.path.join(ICI, "albums", "*.json"))):
        with open(p, encoding="utf-8") as f:
            a = json.load(f)
        construire(p)
        albums.append(a)
    albums.sort(key=lambda a: (-int(a.get("annee", 0)), a["artiste"].lower()))
    cartes = "\n".join(
        f'<a class="card" href="albums/{esc(a["fichier"])}.html" data-k="{esc((a["album"]+" "+a["artiste"]).lower())}">'
        f'<img src="{esc(a["pochette"])}" alt="Pochette de {esc(a["album"])}" loading="lazy">'
        f'<div class="info"><b>{esc(a["album"])}</b><span>{esc(a["artiste"])} · {esc(a.get("annee",""))}</span></div></a>'
        for a in albums)
    page = ACCUEIL.replace("%%CARTES%%", cartes).replace("%%N%%", str(len(albums))).replace("%%S%%", "s" if len(albums) > 1 else "")
    assert "\u2014" not in page
    out = os.path.join(ICI, "docs", "index.html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(page)
    # GitHub Pages : désactive le traitement Jekyll
    open(os.path.join(ICI, "docs", ".nojekyll"), "w").close()
    print(out, len(albums), "album(s)")

if __name__ == "__main__":
    main()
