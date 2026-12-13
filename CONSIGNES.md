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
2. **Varier les types de posts** (demande de l'utilisateur le 8/12/2026) : chaque jour, mélanger au moins un carrousel **motivation** (une histoire vraie inspirante : dépassement, âge, persévérance… label « Motivation ») et des carrousels **éducatifs** (science, santé, histoire, records insolites). Ne pas enchaîner deux jours avec la même répartition.
   Choisir un thème lié à la course (santé, histoire, physiologie, mental, records insolites, nutrition, sommeil, femmes et course, débutants…) qui colle à l'esprit de la marque : chacun court vers sa propre ligne d'arrivée, chaque objectif compte.
3. Trouver 3 faits surprenants, vérifiés sur des sources sérieuses (études, revues scientifiques, organismes officiels). Chaque chiffre doit apparaître dans la source. Pas de conseil médical, pas de chiffre inventé.
4. Écrire `posts/AAAA-MM-JJ-<créneau>/contenu.json` (date = jour de publication) sur le modèle de `posts/2026-12-08/contenu.json` :
   - 4 slides : couverture (accroche) + 3 faits ; la 5e (logo + appel à partager) est ajoutée automatiquement ;
   - titres courts (≤ 8 mots), corps ≤ 2 phrases courtes séparées par `\n` ;
   - **jamais de point en fin de phrase** ;
   - accroche en bas de chaque slide pour pousser à glisser (dernière : courte, positive) ;
   - légende en français, phrase de marque en anglais, **5 hashtags maximum** dont #runningtowards.
5. Générer les slides, puis regarder chacune : aucun texte ne doit déborder ni chevaucher la source ou l'accroche (raccourcir si besoin) :
   `python3 tools/carousel.py posts/AAAA-MM-JJ-<créneau>/contenu.json posts/AAAA-MM-JJ-<créneau>` → `slideN.jpg`
   (l'option `--instagram`, format 4:5, ne sert plus depuis le passage aux Reels)
6. Commit + push sur `main`.
7. Programmer dans Metricool (brand 7662651) sur TikTok à l'heure du créneau (Europe/Paris) avec `autoPublish: true` (publication automatique en public, choix de l'utilisateur le 7/12/2026), `autoAddMusic: true` (musique choisie par TikTok), `commercialContentOwnBrand: true`, médias = liens `https://raw.githubusercontent.com/arshete/runningtowards-media/main/posts/AAAA-MM-JJ-<créneau>/slideN.jpg`.
8. **Instagram : ARRÊTÉ** (décision de l'utilisateur le 13/12/2026). Ne plus rien programmer sur Instagram et ne plus générer de Reel. Les consignes ci-dessous sont conservées pour mémoire uniquement.
   ~~Ancienne consigne :~~ publier le carrousel en **Reel diaporama avec musique** (choix de l'utilisateur le 8/12/2026, remplace les carrousels Instagram), en post séparé à la même heure. Avant, vérifier dans `getScheduledPosts` qu'aucun post Instagram n'est déjà prévu à cette heure (pas de doublon).
   - Vidéo : `python3 tools/reel.py posts/AAAA-MM-JJ-<créneau>` → `reel.mp4` (les 5 slides 9:16, 21 s : couverture 3 s, faits 5,5 s pour avoir le temps de lire, fin 3,5 s ; l'accroche de couverture devient « Reste jusqu'au bout → » car on ne glisse pas dans un Reel). Regarder 2 ou 3 images de la vidéo, commit + push, vérifier que le lien raw répond en 200.
   - Post : provider `instagram`, `instagramData: {"type": "REEL", "showReelOnFeed": true, "audioConfiguration": {"audioId": "<id numérique>"}}`, `autoPublish: true`, même légende, média = `https://raw.githubusercontent.com/arshete/runningtowards-media/main/posts/AAAA-MM-JJ-<créneau>/reel.mp4`.
   - Musique : le compte est un compte de marque, seule la **musique sous licence** (`audioType: music`) est sûre. Ne jamais utiliser un `original_sound` (copie de chanson connue, risque de son coupé). Chercher les sons tendance de la semaine sur le web ; s'ils ne sont pas disponibles en `music`, chercher dans le catalogue par ambiance (ex. « upbeat morning run », « inspiring », « energy ») : un terme de recherche renvoie une liste de candidats, choisir un `audioId` numérique d'un titre `music` qui colle au thème. Varier les musiques d'un jour à l'autre et noter le titre choisi dans `contenu.json` (champ `"musique_instagram"`).
   - Déjà utilisés : Sunny Side Up – Nick Gallant (384023976079933), Energy – Giulio Cercato (1223134719013093), Time – Giulio Cercato (1803086520659611). Autres trouvés : Greatness – Jordan Olmos (1744948239772680), Good Intentions – Giulio Cercato (176637328676799), Shadowrun – Adam Griffith (1776430289811206), Morning Date – The Poison Oaks (1890086947747170), Roadtrip (Instrumental) – Sugartapes (854993129465626), Timeless – Duffrey (429477744524604).
   - Semaine du 10 au 13/12 : Morning Date, Greatness (×2), Roadtrip (×2), Good Intentions, Time, Shadowrun (×2), Sunny Side Up, Energy, Timeless → chercher de nouveaux titres dans le catalogue pour la suite.
   - 14/12 : Good Day – Giulio Cercato (9759056157508092), Cool – LAVLO (1834841137494500), Heros Journey (Instrumental) – Abby Posner (1274149560124013). Autres trouvés le 13/12 : This Feeling – Giulio Cercato (1384365937138378), Power On – Giulio Cercato (2422994201393793), Elevate – Giulio Cercato (24357110390657450), Epic Adventure – Bloom (4489870934582584), Reflect And Rise – Abby Posner (1232530197323594), Fighter – LAVLO (1377485917727304), Go Go Go – T.H.E. (593371403855914)
   - Si Instagram refuse l'accès à la musique (erreur 403), programmer le Reel sans `audioConfiguration` et le signaler dans le message final.

9. **Pas de Facebook** (décision de l'utilisateur le 9/12/2026 : pas de musique possible sur Facebook via Metricool). Ne rien programmer sur Facebook.

10. **Threads** (choix de l'utilisateur le 9/12/2026) : réseau de conversation, on y écrit du texte, on ne recopie pas les carrousels. 1 à 2 messages par jour maximum. Vérifier dans `getScheduledPosts` qu'aucun post Threads n'est déjà prévu ce jour-là.
   - **Le fil du jour, à 12:30** : un fil de 5 messages tiré d'un des carrousels du jour (faits déjà vérifiés, aucun fait nouveau) : 1 accroche (+ 🧵) avec l'image `slide1.jpg` du carrousel, 1 message par fait avec sa source entre parenthèses, 1 message final qui pose une question + « To each their own finish line ». Chaque message ≤ 500 caractères, pas de point en fin de phrase, pas de hashtag. Format Metricool : provider `threads`, `threadsData: {}`, les messages 2 à 5 dans `descendants` (chacun avec `text`, `media: []`, `providers: [{"network": "threads"}]`, `threadsData: {}`), `autoPublish: true`.
   - **La question du soir, à 20:30, 2 à 3 fois par semaine** : un message court sans image qui appelle des réponses, en lien avec un thème du jour (« Tu cours avec ou sans musique ? »). Jamais de conseil médical.
   - **Les coulisses, 1 fois par semaine (dimanche 11:00)** : un fil sur la construction de la marque (nom, logo, t-shirt en développement, tests, lancement prévu au printemps 2027). Ne jamais citer de fournisseur, de prix, ni de démarche administrative ou juridique. Image : une slide de marque (exemple : `posts/threads/2026-12-13-coulisses.jpg`).
   - Dans le message final, donner le lien `plannerUrl` de chaque post Threads.

## Charte
Crème #F3EFE7 · encre #141414 · terre cuite #B5462A · Cormorant Garamond (titres) · Montserrat (textes). Tout est déjà dans `tools/`.
