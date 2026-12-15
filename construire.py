#!/usr/bin/env python3
"""Construit une page de guide d'écoute à partir d'un fichier de données d'album.

Usage : python3 construire.py albums/<fichier>.json [dossier_de_sortie]
Sortie par défaut : site/albums/<fichier>.html
Ne rien modifier ici pour un nouvel album : seules les données changent.
"""
import html, json, os, sys

ICI = os.path.dirname(os.path.abspath(__file__))
ICO = ('<svg class="vico" viewBox="0 0 16 12" width="16" height="12" aria-label="Clip vidéo" role="img"><title>Clip vidéo</title>'
       '<rect x="0.75" y="0.75" width="14.5" height="10.5" fill="none" stroke="currentColor" stroke-width="1.5"/>'
       '<path d="M6 3.2v5.6L10.6 6z" fill="currentColor"/></svg>')

def esc(s):
    return html.escape(str(s), quote=True)

def lire(nom):
    with open(os.path.join(ICI, nom), encoding="utf-8") as f:
        return f.read()

def feat(t):
    inv = str(t.get("invites", "")).strip()
    return f'<small class="feat">feat. {esc(inv)}</small>' if inv and inv.lower() not in ("aucun", "aucune", "-") else ""

def construire(chemin_json, sortie=None):
    with open(chemin_json, encoding="utf-8") as f:
        A = json.load(f)
    M = A["morceaux"]
    total = len(M)
    G = A["genius_prefixe"]
    disques = sorted(A.get("disques", []), key=lambda d: d["debut"])

    def disque(n):
        lab = ""
        for d in disques:
            if n >= d["debut"]:
                lab = d.get("etiquette", d["titre"])
        return lab

    nav, cards = [], []
    for i, t in enumerate(M):
        n = t["n"]
        for d in disques:
            if d["debut"] == n:
                nav.append(f'<div class="navdisc">{esc(d["titre"])}</div>')
        clips = t.get("clips", [])
        nav.append(f'<a class="navitem" href="#t{n}" data-n="{n}"><span class="num">{n:02d}</span>'
                   f'<span class="tt">{esc(t["titre"])}{feat(t)}</span>{ICO if clips else ""}<span class="dur">{esc(t["duree"])}</span></a>')
        prev = f'<a class="btn" href="#t{M[i-1]["n"]}">&larr; Précédent</a>' if i > 0 else '<span></span>'
        nxt = f'<a class="btn" href="#t{M[i+1]["n"]}">Suivant &rarr;</a>' if i < total - 1 else '<span></span>'
        anec = "".join(f"<li>{esc(a)}</li>" for a in t.get("anecdotes", []))
        genres = "".join(f'<span class="gtag" tabindex="0">{esc(g)}<span class="gdef">{esc(A["genres"][g])}</span></span>' for g in t["genres"])
        am = t.get("apple_music_id")
        alb = A["apple_music_album_id"]
        player = (f'<div class="player"><iframe class="am" src="about:blank" allow="autoplay *; encrypted-media *; clipboard-write" '
                  f'sandbox="allow-forms allow-popups allow-same-origin allow-scripts allow-storage-access-by-user-activation allow-top-navigation-by-user-activation" '
                  f'data-src="https://embed.music.apple.com/fr/album/{t["slug_genius"]}/{alb}?i={am}" title="Apple Music : {esc(t["titre"])}"></iframe>\n'
                  f'<div class="pside"><b>{esc(t["titre"])}</b><button class="ptoggle" type="button">Réduire le lecteur</button>'
                  f'<a class="lnk" href="https://music.apple.com/fr/album/{t["slug_genius"]}/{alb}?i={am}" target="_blank" rel="noopener">Ouvrir dans Apple Music</a></div></div>') if am else ""
        clip_html = "".join(
            f'<div class="clip"><h3>{esc(c["libelle"])}</h3><div class="ytbox"><a class="ytthumb" href="https://www.youtube.com/watch?v={c["youtube_id"]}" target="_blank" rel="noopener" title="Lire sur YouTube">'
            f'<img src="https://i.ytimg.com/vi/{c["youtube_id"]}/hqdefault.jpg" alt="" loading="lazy"><span class="play"></span></a>'
            f'<iframe class="yt" src="about:blank" data-src="https://www.youtube-nocookie.com/embed/{c["youtube_id"]}?rel=0" title="{esc(c["libelle"])} : {esc(t["titre"])}" '
            f'allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div>'
            f'<a class="lnk" href="https://www.youtube.com/watch?v={c["youtube_id"]}" target="_blank" rel="noopener">Voir sur YouTube</a></div>'
            for c in clips)
        cards.append(f'''<section class="track" id="t{n}" hidden>
<div class="trackhead">
<div><div class="kicker">{esc(disque(n))}</div>
<h2><span class="num">{n:02d}</span> {esc(t["titre"])}</h2>
<p class="meta">{esc(t["duree"])} · Invités : {esc(t.get("invites","aucun"))} · Production : {esc(t["production"])}</p></div>
<div class="pn">{prev}{nxt}</div>
</div>
{player}
<div class="genre"><span class="glabel">Genre</span>{genres}<p class="gsrc">{esc(t["source_genre"])}</p></div>
<div class="phrase"><h3>En une phrase</h3><p>{esc(t["en_une_phrase"])}</p></div>
<h3>Histoire du morceau</h3><p>{esc(t["histoire"])}</p>
<h3>Le texte en résumé</h3><p class="resume">{esc(t["texte_resume"])}</p>
<h3>Paroles et annotations (Genius)</h3><p class="ghint">Cliquez sur un passage surligné pour afficher l’annotation Genius.</p>
<div class="genwrap"><iframe class="gframe" data-gid="{t["genius_song_id"]}" title="Paroles Genius : {esc(t["titre"])}"></iframe>
<p class="gfall">Si les paroles ne s'affichent pas : <a class="lnk" href="{G}{t["slug_genius"]}-lyrics" target="_blank" rel="noopener">paroles et annotations sur Genius</a></p></div>
<div class="extra">
{("<div><h3>Anecdotes</h3><ul>"+anec+"</ul></div>") if anec else ""}
</div>
{clip_html}
<div class="pn bottom">{prev}{nxt}</div>
</section>''')

    gcss = lire("genius-cadre.css").replace("\n", "")
    gjs = lire("genius-cadre.js").replace("__RECADRAGE__", json.dumps(A.get("recadrage_genius", {})))
    assert "</" not in gcss and "</" not in gjs
    accueil = A.get("lien_accueil", "../index.html")
    home = f'<a class="navhome" href="{esc(accueil)}">&larr; Tous les albums</a>' if accueil else ""
    page = lire("gabarit.html")
    remp = {
        "%%ARTIST%%": esc(A["artiste"]), "%%ALBUM%%": esc(A["album"]), "%%COVER%%": esc(A["pochette"]),
        "%%FACTS%%": "\n".join(f"<dt>{esc(k)}</dt><dd>{esc(v)}</dd>" for k, v in A["fiche"]),
        "%%CTX%%": esc(A["contexte"]), "%%FOOTER%%": esc(A["sources"]), "%%HOME%%": home,
        "%%NAV%%": "\n".join(nav), "%%CARDS%%": "\n".join(cards),
        "%%MOBNAV%%": "".join(f'<a href="#t{t["n"]}" data-n="{t["n"]}">{t["n"]:02d}{ICO if t.get("clips") else ""}</a>' for t in M),
        "%%GCSS%%": json.dumps(gcss), "%%GJS%%": json.dumps(gjs),
    }
    for k, v in remp.items():
        page = page.replace(k, v)
    assert "%%" not in page, "balise non remplacée"
    assert "\u2014" not in page, "tiret long interdit"
    sortie = sortie or os.path.join(ICI, "docs", "albums")
    os.makedirs(sortie, exist_ok=True)
    out = os.path.join(sortie, A["fichier"] + ".html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(page)
    return out

if __name__ == "__main__":
    print(construire(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None))
