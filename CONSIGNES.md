# Carrousel TikTok quotidien Running Towards : consignes

## Rythme : 3 carrousels par jour (heure de Paris)
| Créneau | Heure | Dossier |
|---|---|---|
| matin | 10:00 | `posts/AAAA-MM-JJ-matin/` |
| aprem | 16:00 | `posts/AAAA-MM-JJ-aprem/` |
| soir | 19:00 | `posts/AAAA-MM-JJ-soir/` |

Chaque jour, préparer les 3 carrousels du lendemain : 3 thèmes différents entre eux, suivre le déroulé ci-dessous pour chacun. (L'ancien dossier `posts/2026-12-08/` est un carrousel déjà publié.)

## Déroulé (pour chaque carrousel)
1. Lire tous les `posts/*/contenu.json` pour ne jamais répéter un thème ni un fait.
2. Choisir un thème lié à la course (santé, histoire, physiologie, mental, records insolites, nutrition, sommeil, femmes et course, débutants…) qui colle à l'esprit de la marque : chacun court vers sa propre ligne d'arrivée, chaque objectif compte.
3. Trouver 3 faits surprenants, vérifiés sur des sources sérieuses (études, revues scientifiques, organismes officiels). Chaque chiffre doit apparaître dans la source. Pas de conseil médical, pas de chiffre inventé.
4. Écrire `posts/AAAA-MM-JJ-<créneau>/contenu.json` (date = jour de publication) sur le modèle de `posts/2026-12-08/contenu.json` :
   - 4 slides : couverture (accroche) + 3 faits ; la 5e (logo + appel à partager) est ajoutée automatiquement ;
   - titres courts (≤ 8 mots), corps ≤ 2 phrases courtes séparées par `\n` ;
   - **jamais de point en fin de phrase** ;
   - accroche en bas de chaque slide pour pousser à glisser (dernière : courte, positive) ;
   - légende en français, phrase de marque en anglais, **5 hashtags maximum** dont #runningtowards.
5. Générer les deux formats, puis regarder chaque slide des deux : aucun texte ne doit déborder ni chevaucher la source ou l'accroche (raccourcir si besoin, le format Instagram est le plus serré) :
   - TikTok 9:16 : `python3 tools/carousel.py posts/AAAA-MM-JJ-<créneau>/contenu.json posts/AAAA-MM-JJ-<créneau>` → `slideN.jpg`
   - Instagram 4:5 : `python3 tools/carousel.py posts/AAAA-MM-JJ-<créneau>/contenu.json posts/AAAA-MM-JJ-<créneau> --instagram` → `ig_slideN.jpg`
6. Commit + push sur `main`.
7. Programmer dans Metricool (brand 7662651) sur TikTok à l'heure du créneau (Europe/Paris) avec `autoPublish: true` (publication automatique en public, choix de l'utilisateur le 7/12/2026), `autoAddMusic: true` (musique choisie par TikTok), `commercialContentOwnBrand: true`, médias = liens `https://raw.githubusercontent.com/arshete/runningtowards-media/main/posts/AAAA-MM-JJ-<créneau>/slideN.jpg`.
8. Programmer aussi le même carrousel sur Instagram (choix de l'utilisateur le 8/12/2026), en post séparé à la même heure : provider `instagram`, `instagramData: {"type": "POST"}`, `autoPublish: true`, même légende, médias = les `ig_slideN.jpg` (format 4:5). Avant, vérifier dans `getScheduledPosts` qu'aucun post Instagram n'est déjà prévu à cette heure (pas de doublon).

## Charte
Crème #F3EFE7 · encre #141414 · terre cuite #B5462A · Cormorant Garamond (titres) · Montserrat (textes). Tout est déjà dans `tools/`.
