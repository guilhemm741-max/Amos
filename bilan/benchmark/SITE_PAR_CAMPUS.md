# Audit du site amos-business-school.eu : Nancy face aux 13 autres campus

Relevé du 5 décembre 2026. Sources : les 14 pages `/ecole/campus/<ville>` (HTML brut, zone `<main>` seule), le sitemap (504 adresses), les 183 actualités du blog (une requête par seconde), l'API des événements de `/nous-rencontrer` (`/meet_us/get_data`), le navigateur intégré pour les blocs chargés en JavaScript, et des recherches web.

Note sur les cookies : aucun bandeau de consentement ne s'affiche. Le code de la page appelle `allConsentsGranted()` et fixe `analytics_storage: 'granted'` d'office. Il n'y avait donc rien à refuser, et c'est un problème RGPD à signaler à l'école.

---

## 0. Les constats les plus forts

1. **Les pages campus sortent toutes du même gabarit.** Elles font entre 950 et 1 150 mots, et les blocs « Formations » et « Nos derniers contenus » sont identiques sur les 14 pages, sans filtre par ville. Nancy n'est donc pas plus mal traitée que les autres dans la structure. Sa page est en revanche plus pauvre en preuves locales : **aucune photo dont le nom de fichier contient « NANCY »** (contre 10 pour Toulouse, 8 pour Marseille, 7 pour Lyon et Rennes), **aucun partenaire nommé comme tel**, et une vidéo signée « ACE Education Nancy » plutôt qu'« AMOS ».
2. **Le site cache les partenariats de Nancy.** La page `/ecole/partenaires` affiche « AMOS, Partenaire de l'ASNL », « Partenaire officiel du SLUC Nancy Basket », « Partenaire du VNVB » et « Partenaire du FC Metz ». Mais la page de Nancy se contente d'écrire que les étudiants « évoluent au contact » de ces clubs, et range le FC Metz parmi les clubs « à proximité ». À l'inverse, Aix écrit « est partenaire du Venelles Basket », et Nice « travaille avec un réseau de partenaires ».
3. **Il reste une erreur de copier-coller : « l'école permettra aux étudiants de l'ESDAC »** (rubrique Transports). Aix et Marseille citent l'ESDAC à bon droit, puisqu'elles partagent leur campus avec elle. À Nancy, c'est un reste d'un texte de l'ESDAC, comme « attraits culturels et artistiques » dans la rubrique Vie étudiante. La page se contredit aussi : la gare est à « 5 minutes à pied » dans Transports et à « 8 minutes à pied » dans la FAQ.
4. **Les photos « TOULOUSE_GALA » et « AIX » ne visent pas Nancy en particulier.** Elles illustrent les deux encarts de fin de page (« Prêt à candidater ? » et « Participez aux événements »), qui reviennent à l'identique sur les 14 pages. L'image « Location CMH » figure elle aussi partout.
5. **Les actualités de Nancy sont quasi absentes.** Sur 183 articles, **un seul** porte sur Nancy (Maé Voinson, 25/11/2026). Il y en a **0 en 2025** et 1 en 2026, contre 11 et 12 pour Marseille et 12 et 9 pour Aix. Metz n'apparaît qu'en passant, dans 2 articles (l'origine d'un étudiant d'Aix et une étape de tournoi).
6. **La première Portes Ouvertes de Nancy, le 30/01/2027, est la plus tardive du réseau.** Partout ailleurs, la première PO a lieu entre le 5 décembre et le 20 janvier. Le Campus Tour de Nancy tombe un **lundi** (07/12/2026) de 14 h à 14 h 30, en plein temps de cours pour un lycéen. La réunion en ligne du 16/12 est la même pour tous les campus.
7. **Aucun prix n'est affiché nulle part.** Le prix n'existe que dans le code (données structurées JSON-LD) : 7 090 € en Bachelor 1, à l'identique sur les 14 campus. Sur la fiche, un bouton « Ajouter au panier » remplace l'affichage du prix.
8. **Les noms de formations changent d'une page à l'autre.** Le même Bachelor porte au moins 6 noms. La FAQ de Nancy annonce encore « Bachelor Marketing, Commercial & Évènementiel Sport » et « Mastère Management Sport, Marketing & Communication », que la page `/nos-formations` ne propose plus. Le carrousel de la page Nancy montre le Mastère AI for Sports, que les données de la boutique n'ouvrent qu'à Paris, Lyon, Lille et Marseille.
9. **Le référencement profite à WIN Sport School.** Sur les 4 recherches, AMOS Nancy n'apparaît par son site officiel qu'une fois, en 2e position, et par une **ancienne adresse (`/?p=9591`) qui renvoie aujourd'hui vers l'accueil générique**. Diplomeo domine les résultats : AMOS Nancy y a **1 avis**, contre **31 avis (4,7/5)** pour WIN Nancy. Onisep fiche WIN Sport School Nancy, mais pas AMOS Nancy.

---

## 1. Pages campus : tableau comparatif

Méthode : texte de la zone `<main>` sans balises ; images comptées par nom de fichier unique (paire jpg/webp dédoublonnée), hors images de gabarit (`AMOS_BUBBLE_MAIN_GREEN`, `Location CMH`, `2025_AMOS_TOULOUSE_GALA_2`, `2025_AMOS_AIX_SPO_JANVIER_03`), qui sont présentes sur les 14 pages. Le « pseudo affiché » est le texte « @… Suivez nos étudiants sur Instagram » ; le « compte intégré » est celui du lecteur Instagram (`data-instagram-page`).

| Campus | Mots | Photos propres | dont nom de fichier = la ville | Photos d'une autre ville ou école | Vidéo YouTube | Chiffres clés affichés | Partenaires revendiqués dans la FAQ | Pseudo affiché / compte intégré |
|---|---|---|---|---|---|---|---|---|
| Nice | 1 149 | 24 | 3 | 2 (ESDAC Nice, « LBA ESDAC Bordeaux ») | non | 2022 nouveau campus | oui (« réseau de partenaires ») | @amos_nice_cotedazur / identique |
| Nantes | 1 148 | 18 | 3 | 0 | oui (drone AMOS Nantes) | **aucun** | « au contact » | @amos_nantes / amosnantes ≠ |
| Toulouse | 1 109 | 18 | **10** | 0 | non | 1re ville étudiante, ville active et sportive | « au contact » | @amos_toulouse / amosschool_toulouse ≠ |
| Rennes | 1 079 | 18 | 7 | 0 | oui | 1re métropole qualité de vie, 1er pôle universitaire de l'Ouest | oui (« a noué des partenariats ») | @amos_rennes / identique |
| Marseille | 1 077 | 19 | 8 | 5 (AIX_MARSEILLE, communes) | non | 2012 ouverture, 10 000 emplois | oui | @amos_marseille / amosmarseille ≠ |
| Paris | 1 064 | 19 | 0 | 0 | oui (drone AMOS Paris) | 2005 premier campus | « au contact » | @amos_paris / amosschool_paris ≠ |
| **Nancy** | **1 050** | **16** (dont 8 vignettes Instagram) | **0** | 0 | oui, mais titrée **« ACE Education Nancy »** | 2e aire en densité d'étudiants, +30 événements/an | **non** (« évoluent au contact ») | **@amos_nancy / amosschool_nancy ≠** |
| Aix-en-Provence | 1 047 | 18 | 4 | 5 (ESDAC Aix, ESBS Valence…) | non | 2026 modernisation | oui (« est partenaire ») | @amos_aix / identique |
| Lille | 1 042 | 17 | 5 | 1 (BORDEAUX_PARTENARIAT_SEMI en image d'ouverture) | oui | 131 000 étudiants | oui | @amos_lille / amoslille ≠ |
| Clermont-Ferrand | 1 023 | **8** | 1 | 0 | non | 40 000 étudiants, ville apprenante UNESCO | « au contact » | @amos_sportbusiness / amossportbusiness ≠ |
| Lyon | 1 002 | 18 | 7 | 0 | oui | 1re asso sportive universitaire, 2e ville étudiante | « tisse des liens » | @amos_lyon / amoschool_lyon ≠ |
| Montpellier | 979 | 19 | 5 | 0 | oui (« AMOS, ESDAC & EIDM ») | 2022 nouveau campus, capitale sportive | « au contact » | @amos_montpellier / identique |
| Strasbourg | 963 | 18 | 5 | 0 | non | 220 clubs (le slogan figure en double) | proches de « partenaires locaux » | @amos_strasbourg / identique |
| Bordeaux | 951 | 18 | 6 | 0 | non dans `<main>`* | 92 000 étudiants | « aux côtés des clubs » | @amos_bordeaux / identique |

\* Bordeaux comporte un bloc « Visite du campus en drone » dont la vidéo (HDeAowYCZHk) n'a pas pu être identifiée.

**Rubriques communes aux 14 pages :** témoignages d'étudiants (aucun, nulle part), FAQ (6 questions partout), Studapart (13/14), « Nos derniers contenus » et carrousel de formations (14/14, identiques).

**Classement de Nancy :**
- texte : 7e sur 14, dans la moyenne ;
- photos propres : 13e sur 14, devant Clermont seulement ; la moitié sont des vignettes Instagram, et **aucune photo n'est nommée « Nancy »** (seule Paris est dans ce cas, avec des photos d'un même reportage, A67…) ;
- partenaires revendiqués : en dernier, avec 7 autres campus, alors que 4 partenaires lorrains figurent sur la page Partenaires ;
- actualités : 13e sur 14 ;
- **c'est la seule page dont le texte contient un copier-coller fautif d'une autre école.**

### Preuves (page Nancy, https://www.amos-business-school.eu/ecole/campus/nancy)
- Transports : « l'école permettra aux étudiants de l'ESDAC de bénéficier de tous les avantages ».
- Transports : gare « à 5min à pied » ; FAQ : « la gare de Nancy est à 8 minutes à pied ».
- FAQ partenaires : « Les étudiants d'AMOS Nancy évoluent au contact de l'AS Nancy Lorraine… du VNVB et, à proximité, du Metz Handball ». En face, https://www.amos-business-school.eu/ecole/partenaires : « AMOS, Partenaire de l'ASNL », « Partenaire officiel du SLUC Nancy Basket », « Partenaire du VNVB », « Partenaire du FC Metz ».
- FAQ formations : « trois formations… le Bachelor Chargé de Projets Évènementiels…, le Bachelor Marketing, Commercial & Évènementiel Sport et le Mastère Management Sport, Marketing & Communication ». Ce sont d'anciens noms, et ils ne correspondent pas au carrousel affiché juste au-dessus.
- Vidéo YouTube xZQSv925K9Q, titre oEmbed : « ACE Education Nancy | Visite du campus en drone ». Lille, Lyon, Nantes et Paris ont une vidéo titrée « AMOS <ville> ».
- Instagram : le texte affiche « @amos_nancy », mais le lecteur intégré pointe vers `instagram.com/amosschool_nancy/embed`. Le même écart existe sur 8 campus sur 14.

### Blocs dynamiques, vérifiés dans le navigateur
- **« Nos derniers contenus »** (filtre 10, 4 articles) : la même liste figure sur Nancy, Strasbourg, Lyon et Lille. Ce sont les 4 derniers articles du réseau : Raphaëlle Rivest (Montpellier, 04/12), 5 km Matmut (Paris, 03/12), Running Club AMOS Paris, AMOS x Sporsora. Aucun ne parle de Nancy, alors que l'article sur Maé Voinson date du 25/11. Le titre « Nos derniers contenus » apparaît deux fois sur la page, et dans le code source le second bloc ne contient que le message d'attente « Votre snippet dynamique s'affichera ici ».
- **« Les formations à AMOS Nancy »** (filtre 12, liste fixe de noms de produits) : le carrousel est identique sur tous les campus. Il présente le Bachelor Chargé de Projets Évènementiels, le Mastère Manager des Stratégies Marketing & Communication du Sport, le Parcours SHN, le Bachelor IA & Sport Business et le Mastère AI for Sports. Or le Mastère AI for Sports n'a de variante tarifaire qu'à Lille, Lyon, Marseille et Paris, et la FAQ du Bachelor IA dit « Campus AMOS de Paris, Lyon, Lille et Marseille » alors que la boutique propose une variante Nancy à 7 090 €.

---

## 2. Actualités par campus

183 articles uniques sous `/actualites-amos/` (le sitemap liste aussi les mêmes 183 sous `/blog/actualites-amos/`, d'où les 369 adresses). La date est celle de `article:published_time`. L'article est attribué à une ville si son titre la nomme, sinon à la ville la plus citée dans le texte (au moins 2 fois). Les articles « Aix-Marseille » comptent pour les deux villes.

Point technique : 18 adresses du sitemap contenant « œ » renvoient « Page Not Found » si elles ne sont pas encodées. Elles fonctionnent une fois encodées (%C5%93).

| Campus | Total | 2026 | 2025 | 2024 | 2020-2023 | Dernier article |
|---|---|---|---|---|---|---|
| Marseille | 38 | 11 | 12 | 4 | 11 | 27/11/2026 |
| Aix-en-Provence | 29 | 12 | 9 | 4 | 4 | 18/11/2026 |
| Toulouse | 19 | 5 | 5 | 7 | 2 | 26/11/2026 |
| Nantes | 15 | 3 | 2 | 3 | 7 | 26/11/2026 |
| Bordeaux | 14 | 3 | 4 | 2 | 5 | 15/06/2026 |
| Lille | 14 | 2 | 1 | 4 | 7 | 19/11/2026 |
| Montpellier | 11 | 3 | 1 | 2 | 5 | 04/12/2026 |
| Nice | 10 | 9 | 0 | 0 | 1 | 20/11/2026 |
| Paris | 9 | 9 | 0 | 0 | 0 | 03/12/2026 |
| Rennes | 6 | 4 | 0 | 1 | 1 | 28/10/2026 |
| Lyon | 6 | 2 | 1 | 1 | 2 | 05/11/2026 |
| Clermont-Ferrand | 2 | 2 | 0 | 0 | 0 | 20/11/2026 |
| **Nancy** | **1** | **1** | **0** | 0 | 0 | 25/11/2026 |
| Strasbourg | 1 | 0 | 0 | 0 | 1 | 29/09/2022 |
| Réseau / général | 30 | 5 | 5 | 8 | 11 | – |

**Nancy et Metz dans les actualités :**
- 2026 : 1 article consacré à Nancy, https://www.amos-business-school.eu/actualites-amos/mae-voinson-entre-equipe-de-france-et-etudes-a-amos-nancy-un-double-projet-ambitieux (25/11/2026). Nancy est aussi citée dans la liste des campus de « 5 raisons de rejoindre un campus AMOS » (26/11/2026) et dans le lien « article suivant » de l'article STAPS ou AMOS.
- 2025 : **0**.
- Metz : 0 article. Seules deux mentions incidentes : « originaire de Metz » (Josselin Fontana, étudiant d'Aix, 2024) et Metz comme étape d'un tournoi (Baptiste Deyris, 2024).
- Aucun article ne parle des partenariats ASNL, SLUC, VNVB ou FC Metz, alors que la page Partenaires les affiche.

---

## 3. Événements (`/nous-rencontrer`, données de l'API `/meet_us/get_data`, 5/12/2026)

| Campus | Portes Ouvertes à venir | Campus Tour | Réunion d'information |
|---|---|---|---|
| Paris | 17/12/2026 (soirée), 09/01/2027 | type non proposé | 16/12 en ligne |
| Aix-en-Provence | 20/01/2027 (soirée) | 09/12/2026 | 16/12 en ligne |
| Bordeaux | 17/12/2026 (soirée), 16/01/2027 | 09/12/2026 | 16/12 en ligne |
| Clermont-Ferrand | 12/12/2026 (matinée) | 09/12/2026 | 16/12 en ligne |
| Lille | 05/12/2026 | 16/12/2026 | 16/12 en ligne |
| Lyon | 12/12/2026 | 09/12/2026 | 16/12 en ligne |
| Marseille | 12/12/2026 (matinée) | 09/12/2026 | 16/12 en ligne |
| Montpellier | 15/12/2026 (soirée) | 08/12/2026 | 16/12 en ligne |
| **Nancy** | **30/01/2027** (samedi, 9 h 30-16 h) | **07/12/2026, un lundi, 14 h-14 h 30** | 16/12 en ligne |
| Nantes | aucune | 16/12/2026 | 16/12 en ligne |
| Nice | 05/12/2026 | aucun (« de nouvelles dates seront bientôt disponibles ») | 16/12 en ligne |
| Rennes | 12/12/2026, 16/01/2027 | 09/12/2026 | 16/12 en ligne |
| Strasbourg | aucune | 16/12/2026 | 16/12 en ligne |
| Toulouse | 16/12/2026 (soirée), 16/01/2027 | 08/12/2026 | 16/12 en ligne |

Les 3 événements de Nancy sont confirmés. La réunion d'information du 16/12 est **une seule séance nationale**, intitulée « Réunion d'information AMOS Sport Business School », qui s'affiche sous chaque campus. **Nancy n'a donc qu'un seul événement qui lui est propre avant février, en dehors du Campus Tour du lundi.** Six campus ont une Portes Ouvertes avant Noël, et Nancy est le seul à attendre fin janvier, après la rentrée des vœux Parcoursup. Sur la page, Paris est présélectionné : il faut cliquer sur « NANCY », puis sur l'onglet « Campus Tour ».

---

## 4. Parcours d'un lycéen de Nancy (depuis https://www.amos-business-school.eu/)

| Objectif | Chemin | Clics | Freins |
|---|---|---|---|
| Trouver Nancy | Menu « Campus », puis « NANCY » (ou la grille « 16 campus » en bas de l'accueil) | 2 | Rien de particulier. La grille de l'accueil répète la liste 3 fois (carrousel). |
| Voir les formations ouvertes à Nancy | Page Nancy, puis carrousel « Les formations à AMOS Nancy » (3 visibles, flèches) | 2 + 1 à 2 | Le carrousel est le même pour tous les campus et inclut le Mastère AI for Sports, non ouvert à Nancy. La FAQ de la page cite d'anciens noms. Le bouton « Découvrez les formations » mène à `/formations`, le catalogue général, sans filtre Nancy. |
| Connaître le prix | **Impossible.** Aucune page n'affiche les frais de scolarité. | – | 7 090 € (B1) ne figure que dans les données JSON-LD. La fiche affiche « Liste de prix : - » et « Ajouter au panier ». La page `/alternance/frais-de-scolarite-financement` ne parle que des aides à l'alternance. Un parent n'a aucun chiffre. |
| Trouver les dates | Page Nancy, bouton « Nous rencontrer », clic sur NANCY, puis clic sur l'onglet du type d'événement | 4 à 5 | Paris est présélectionné. Les dates de Nancy n'apparaissent pas sur la page campus. |
| Candidater | Bouton « Candidater » de la page Nancy | 3 | On arrive sur un formulaire `/admission` générique, où il faut rechoisir le campus et la formation. La liste propose à la fois « Bachelor Chargé de Projets Évènementiels… » et « Bachelor Marketing, Commercial & Evènementiel Sport », dont on ne sait pas s'il est encore ouvert. Un champ « Marque : AMOS ESDAC CMH ENAAI EIDM » s'affiche, ce qui peut dérouter. |

### Flous et contradictions relevés

- **Le même Bachelor porte au moins 6 noms :** « Bachelor Chargé de Projets Évènementiels - Marketing & Commercial Sport » (fiche) ; « Bachelor Chargé de projets événementiels » (`/nos-formations`) ; « Bachelor Sport Business - Chargé de projets évènementiels » (FAQ de la fiche) ; « Bachelor Marketing, Commercial & Évènementiel Sport » (FAQ Nancy, formulaire, ancienne fiche toujours en ligne `/shop/bachelor-marketing-commercial-evenementiel-sport`) ; « Bachelor 1 - Marketing et Evènementiel Sport » (Diplomeo) ; et le titre de l'onglet, « Bachelor Chargé Projets Événementiels – Sport en alternance », alors que l'alternance ne commence qu'en 3e année.
- **Le Mastère porte au moins 4 noms :** « Mastère Management Sport, Marketing & Communication » (FAQ Nancy), « Mastère Manager des Stratégies Marketing & Communication du Sport » (carrousel), « Mastère Stratégies Marketing & Communication du Sport » (`/nos-formations`), « Mastère 1/2 - Manager des Organisations Sportives » (Diplomeo).
- **Les rentrées affichées sont celles de 2027.** Les fiches indiquent « Septembre 2027 » et l'accueil « Rentrée janvier 2027 / septembre 2027 ». Le formulaire d'admission propose 2026-2027 à 2029-2030.
- **Certification (RNCP) :** la fiche du Bachelor vise le titre « RNCP41995 "Chargé de projets évènementiels"… enregistré le 27/02/2026… délivré par Mediaschool Group ». Le diplôme d'école, lui, est « délivré par ACE Education ». Le taux d'insertion affiché porte sur un autre titre (« RNCP 34317 - Responsable Marketing et Evènementiel Sport, promotion 2024, source certificateur Ace Education »). Le Mastère est « co-délivré par MediaSchool Paris et MediaSchool Group » (RNCP38504). Un parent qui lit « Mediaschool » n'a aucune explication.
- **La FAQ du Bachelor IA se contredit :** « L'adossement… à un titre RNCP de niveau 6 est envisagé… en cours d'exploration », puis « Oui, via le titre RNCP42057 ».
- **Le nombre de campus varie :** « 16 campus » (accueil, formations), « 14 campus AMOS » (FAQ de la fiche), « 17 campus » sur Diplomeo.
- **La date d'ouverture est floue :** `/faq` indique « Nancy en 2023 ». La page Nancy ne donne aucune date, alors que 6 campus affichent leur année d'ouverture comme chiffre clé.
- **Données de la page Nancy :** le contact (« bcorrege@ace-education.com », 07 56 28 86 84) porte le domaine ACE et non AMOS. C'est le cas sur tous les campus, ce n'est donc pas un problème propre à Nancy.

---

## 5. Référencement (WebSearch, 5/12/2026)

Le moteur de WebSearch n'est pas Google France : les rangs sont indicatifs.

| Requête | Ce qui ressort en tête | AMOS Nancy (site officiel) | AMOS Nancy sur un tiers |
|---|---|---|---|
| école sport business Nancy | 1. Diplomeo AMOS Nancy ; 2. **amos-business-school.eu/?p=9591** ; 3. L'Etudiant (fiche AMOS nationale) ; 4. Diplomeo WIN Nancy ; 5. Orientation.com WIN ; 6. Onisep WIN Nancy… | **rang 2**, mais l'adresse renvoie aujourd'hui vers l'accueil générique | Diplomeo, rangs 1, 8 et 14 |
| école management du sport Nancy | 1. Orientation.com WIN ; 2. Orientation.com liste ; 3. Diplomeo WIN Bachelor ; 4. L'Etudiant AMOS ; 5. Diplomeo WIN ; 7. Diplomeo AMOS Nancy ; Université de Lorraine (master STAPS) | **absent** | Diplomeo, rangs 7 et 15 |
| bachelor sport Nancy | 1. Diplomeo « bachelor sport à Nancy » ; 2. Diplomeo WIN Bachelor ; 3. sportmag ; 4. Orientation.com ; Université de Lorraine ; 7. L'Etudiant AMOS | **absent** | L'Etudiant (national), rang 7 |
| école de commerce sport Nancy | 1. Diplomeo AMOS Nancy ; 2. Diplomeo WIN Nancy ; 3. Diplomeo écoles de commerce Nancy ; 5-6. Onisep WIN ; 8. Diplomeo Mastère 2 AMOS Nancy ; IUT Charlemagne (DU Sport, commerce) | **absent** | Diplomeo, rangs 1 et 8 |

**Présence sur les annuaires :**

| Annuaire | AMOS Nancy | WIN Sport School Nancy |
|---|---|---|
| Diplomeo | Oui : https://diplomeo.com/etablissement-amos_sport_business_school_nancy-13079. **1 avis (5/5)**, pas d'adresse, d'anciens noms (« Bachelor 1/2/3 - Marketing et Evènementiel Sport », « Master - Of Business in Sport » avec un RNCP « JO du 17/03/2016 », « Mastère 1/2 - Manager des Organisations Sportives »), « 17 campus » puis « 14 campus » | Oui : https://diplomeo.com/etablissement-win_sport_school_nancy-11382. **31 avis, 4,74/5**, 8 formations |
| L'Etudiant | Une fiche AMOS nationale seulement (amos-l-ecole-de-commerce-du-sport-business-1). Aucune fiche propre à Nancy n'est sortie dans les résultats. | non vérifié |
| Studyrama | Aucun résultat pour AMOS Nancy | non vérifié |
| Onisep | **Aucun résultat** pour AMOS Nancy (la recherche directe sur onisep.fr est bloquée, erreur 403) | **Fiché** : https://www.onisep.fr/ressources/structures-enseignement/grand-est/meurthe-et-moselle/win-sport-school-nancy, avec 2 formations RNCP |
| Orientation.com | non trouvé | Oui (win-sport-nancy) |

Les anciennes pages anglaises du site (`/?p=9591` « Sport Business School in Nancy », `/?p=9331`…) sont encore indexées. D'après les extraits des moteurs, elles citent « Nancy Handball » et une ancienne directrice. Comme elles renvoient vers l'accueil, l'ancienneté de ce référencement profite à un contenu qui n'existe plus. Ces adresses devraient rediriger (redirection 301) vers `/ecole/campus/nancy`.

---

## 6. Pistes pour la rentrée 2027-28, tirées de ces constats

1. Corriger la page Nancy : retirer « ESDAC », harmoniser 5 ou 8 minutes, aligner les noms de formations et le pseudo Instagram (@amosschool_nancy).
2. Écrire en toutes lettres « partenaire officiel » de l'ASNL, du SLUC, du VNVB et du FC Metz, avec leurs logos, et ajouter un chiffre local (nombre d'alternants, d'étudiants, date d'ouverture 2023).
3. Remplacer les photos génériques par des photos nommées « 2026_AMOS_NANCY_… » et publier une vidéo signée AMOS Nancy.
4. Publier au moins un article par mois sur Nancy et la Lorraine : partenariats, Meeting Stanislas, étudiants.
5. Avancer une Portes Ouvertes avant Noël et placer les Campus Tours le mercredi après-midi ou le samedi.
6. Demander des avis Diplomeo aux étudiants actuels (1 contre 31) et faire référencer AMOS Nancy sur Onisep.
7. Afficher le prix, ou au moins une fourchette avec les aides, et expliquer en une phrase la double délivrance ACE Education / Mediaschool.
