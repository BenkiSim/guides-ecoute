# Guide de fabrication : guide d'écoute d'album

Ce dossier contient tout ce qu'il faut pour produire, pour n'importe quel album, une page identique à celle de *The Year of Madness & The Mystery Century* (Father of Peace), puis un site avec une page d'accueil en grille de pochettes.

Principe : **la mise en page ne change jamais**. Pour un nouvel album, on écrit uniquement un fichier de données (`albums/<nom>.json`), puis on lance le script. Le gabarit, les scripts et les fichiers `genius-cadre.*` ne se modifient pas.

## 1. Contenu du dossier

| Fichier | Rôle | Se modifie ? |
|---|---|---|
| `gabarit.html` | Mise en page, styles, navigation, lecteurs | Jamais |
| `genius-cadre.css`, `genius-cadre.js` | Fenêtre d'annotation Genius (une seule annotation, collante au défilement) | Jamais |
| `construire.py` | Fabrique une page d'album à partir d'un JSON | Jamais |
| `construire_site.py` | Fabrique toutes les pages + `docs/index.html` (grille de pochettes) | Jamais |
| `albums/*.json` | Données d'un album | Oui, un fichier par album |
| `docs/` | Résultat à publier (GitHub Pages ou autre) | Généré |

## 2. Fabriquer une page

```
python3 construire_site.py
```

Le script construit `docs/albums/<fichier>.html` pour chaque JSON, puis `docs/index.html`. Il s'arrête avec une erreur s'il reste une balise `%%...%%` ou un tiret long. Pour un seul album : `python3 construire.py albums/<fichier>.json`.

## 3. Le fichier de données, champ par champ

Partir d'une copie de `albums/father-of-peace-the-year-of-madness-and-the-mystery-century.json` et remplacer chaque valeur.

**Album**
- `fichier` : nom du fichier de sortie, en minuscules et tirets (`artiste-titre-de-l-album`).
- `artiste`, `album`, `annee` (nombre).
- `pochette` : URL de la pochette originale en couleur (image Genius `images.genius.com/...1000x1000...` de préférence). Pas de filtre noir et blanc.
- `apple_music_album_id` : nombre à la fin de l'URL Apple Music de l'album (`music.apple.com/fr/album/<slug>/<ID>`).
- `genius_prefixe` : début des URL Genius de l'artiste, par ex. `https://genius.com/Father-of-peace-` (la page de paroles est `<prefixe><slug_genius>-lyrics`).
- `fiche` : liste de paires `[intitulé, valeur]` affichées dans l'en-tête. Toujours dans cet ordre : Sortie, Label, Genre, Format, Groupe (ou Artiste). Une seule ligne par information.
- `contexte` : 3 à 4 phrases sur la place de l'album dans la carrière de l'artiste.
- `disques` : une entrée par disque ou partie, avec `debut` (numéro du premier morceau), `titre` (menu) et `etiquette` (au-dessus du titre du morceau). Album simple : une seule entrée `{"debut":1,"titre":"Tracklist","etiquette":"<Album> (<année>)"}`.
- `sources` : phrase de pied de page listant les sources réellement utilisées.
- `genres` : dictionnaire `nom du genre : définition` (2 phrases : origine et date, traits sonores, 2 ou 3 références). Seuls les genres utilisés par les morceaux.
- `recadrage_genius` : voir section 5. `{}` si aucun morceau n'est annoté sur Genius.
- `lien_accueil` (facultatif) : par défaut `../index.html`. Mettre `""` pour une page isolée sans lien de retour.

**Morceau** (`morceaux`, dans l'ordre de la tracklist)
- `n`, `titre`, `duree` (`m:ss`), `invites` (artistes en featuring séparés par des virgules, `aucun` si personne ; affichés en « feat. » dans la tracklist), `production`.
- `slug_genius` : partie de l'URL Genius entre le préfixe et `-lyrics`.
- `genius_song_id` : identifiant numérique Genius du morceau (visible dans le code de la page Genius : `"song_id":...`, ou via `genius.com/songs/<id>`).
- `apple_music_id` : paramètre `?i=` de l'URL Apple Music du morceau.
- `genres` : 1 à 3 noms présents dans `genres`, du plus fiable au moins sûr.
- `source_genre` : d'où vient la classification (Genius, Rate Your Music, critique, Wikipédia). Ne jamais inventer un genre.
- `en_une_phrase` : une phrase.
- `histoire` : contexte de création, sortie en single, réception, place dans l'album.
- `texte_resume` : résumé du texte en français. Jamais les paroles complètes ; citations courtes (une ligne) seulement.
- `anecdotes` : liste, **uniquement si pertinentes** (pas de nombre de vues, pas de détail typographique). Liste vide sinon.
- `clips` : clips officiels de la chaîne YouTube de l'artiste, `{"youtube_id": "...", "libelle": "Clip officiel"}`. Les visualizers et lyric videos ne comptent pas. Une variante officielle peut être ajoutée (`"Clip officiel, version cordes"`). L'icône de clip apparaît alors automatiquement dans la tracklist.

## 4. Règles de rédaction

- Français, ton académique et descriptif (demande de Simon, 15/12/2026) : analyser plutôt qu'interpréter, constater ce que dit le texte et ce que relèvent les sources, sans formules enthousiastes ni hypothèses présentées comme évidentes.
- Pas de traductions approximatives des paroles anglaises : décrire le propos en français, citer au besoin quelques mots en anglais entre guillemets, sans les traduire mot à mot.
- Aucune consigne d'usage dans les pages (« cliquez sur… », « si les paroles ne s'affichent pas… ») : Simon les a fait retirer.
- Aucun tiret long (le script refuse le fichier), aucun émoji.
- Chaque affirmation doit venir d'une source (Genius, critiques, pages officielles). Les dates contradictoires sont signalées entre parenthèses.
- Ne jamais réécrire ni traduire les annotations Genius dans la page : elles sont affichées par Genius lui-même.

## 5. Recadrage des annotations Genius

Le panneau Genius liste toutes les annotations du morceau. Pour n'en montrer qu'une, la page le recadre grâce à `recadrage_genius` : pour chaque identifiant d'annotation (`data-genius-referent-id`), la position `[haut, bas]` en pixels de la carte active dans le panneau, à 440 px de large, sans zoom.

Préchargement : au chargement de chaque morceau, `genius-cadre.js` clique lui-même deux fois sur chaque passage (120 ms d'écart, après une phase d'attente qui clique le premier passage jusqu'à ce que le panneau ait la classe `showing`), panneau masqué par la classe `gpre` sur `html`. Toutes les cartes sont ainsi chargées d'un coup et la mise en page du panneau est toujours la même. Un vrai clic de l'utilisateur interrompt le préchargement. L'iframe interne mesure 14000 px de haut (certaines cartes dépassent 10000 px).

Procédure de mesure (automatisable, navigateur intégré ou Chrome) :
1. Ouvrir un onglet sur `https://genius.com/api/songs/<genius_song_id>` (même origine que l'embed), y écrire par `document.write` un document contenant `genius-cadre.css`, `genius-cadre.js` et l'embed `https://genius.com/songs/<id>/embed.js`.
2. Attendre la fin du préchargement (classe `gpre` retirée), cliquer le dernier passage pour afficher le panneau.
3. Lire dans `contentDocument` de l'iframe du panneau chaque carte `.annotations_for_back_page > .embedded_annotation` : identifiant dans le href de `a.referent_content`, position par `getBoundingClientRect` (haut et bas relatifs au document du panneau).
4. Ne pas utiliser de zoom CSS. Deux mesures successives doivent donner les mêmes valeurs.
5. Reporter `"<id>": [haut, bas]` dans le JSON, reconstruire, puis vérifier qu'un clic n'affiche qu'une annotation.

Si Genius ajoute ou modifie une annotation, refaire les mesures de ce morceau.

## 6. Vérifications avant livraison

- `python3 construire_site.py` sans erreur.
- Le script de la page passe `node --check`.
- Dans un navigateur : changement de morceau sans rechargement, lecteur Apple Music et clip qui s'arrêtent en changeant de morceau, annotations cadrées, pochette en couleur.
- Typographie : Pirata One (police gothique, Google Fonts) uniquement pour le grand titre de l'accueil et le titre de l'album en tête de chaque guide ; tout le reste en Archivo, numéros et durées en Helvetica à chiffres alignés.
- Lecteur Apple Music : barre fixe sur toute la largeur de la fenêtre, qui montre l'embed officiel en entier, réduit à 60 % (iframe de largeur `100% / .6` et 175 px de haut avec `transform:scale(.6)` dans une fenêtre `.pcrop` extensible de 105 px de haut ; 52 % sur téléphone). Ne pas recadrer l'embed : son contenu change pendant la lecture. Le bouton « Réduire » ne garde qu'une ligne avec le titre, la lecture continue.
- En local (`file://`), YouTube refuse la lecture intégrée : la page affiche alors une vignette qui ouvre YouTube. En ligne (https) ou via `python3 -m http.server`, le clip se lit dans la page.

## 7. Publication

Publier le contenu de `docs/` (voir la réponse sur l'hébergement : GitHub Pages, Cloudflare Pages ou Netlify). La page d'accueil se met à jour toute seule à chaque `construire_site.py` : un nouveau JSON dans `albums/` ajoute une pochette à la grille.
