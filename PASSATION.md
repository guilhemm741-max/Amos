# Passation : publicités AMOS Nancy

Document écrit par la session cloud précédente, pour que la nouvelle session (sur l'ordinateur du client) reprenne sans que le client ait à tout réexpliquer. **Lis-le en entier, puis lis `bilan/ANALYSE_AMOS_NANCY.md` et `concepts/SCENARIOS.md`.**

## 1. Le projet

Le client est étudiant à **AMOS Sport Business School, campus de Nancy**. Avec son projet **Hexagoal** (plateforme fictive de streaming du football français, visualiseur 3D de stades, et trois films publicitaires déjà produits avec Claude), il veut proposer à AMOS Nancy de réaliser **des publicités pour la rentrée 2027-2028**. En échange, il espère de la visibilité pour Hexagoal, une aide financière, ou toute autre forme de soutien.

Les publicités doivent :
- être **centrées sur AMOS Nancy**, pas sur AMOS en général : le client l'a demandé explicitement ;
- être **modernes, tout en restant professionnelles** ;
- viser deux cibles :
  - les **lycéens** qui cherchent une école après le bac ;
  - les **étudiants post-bac qui veulent se réorienter** ;
- citer **en petit** les **partenaires d'AMOS Nancy** (demande du client).

## 2. Décisions du client

Le client a d'abord demandé trois pubs, puis a tranché : **deux publicités**.

1. **Motion design futuriste** : présenter le principe de l'école, dans le style futuriste qu'il aime (verre liquide, glace, 3D en relief, comme le film B « Verre liquide » d'Hexagoal).
2. **Film classique** : montrer tout ce que font les étudiants à AMOS Nancy, en réutilisant les contenus Instagram et TikTok de l'école (on voit les étudiants réaliser leurs missions).

Autres décisions :
- **Le bon compte Instagram est @amosschool_nancy** (https://www.instagram.com/amosschool_nancy/). Le site d'AMOS affiche à tort « @amos_nancy ».
- Le stade Marcel-Picot « ne fait pas rêver » : ne pas en faire un symbole.
- L'argument « **hors Parcoursup** » est jugé très vendeur par le client.
- Il veut une **analyse très approfondie** de tout ce que propose AMOS (site, Instagram, TikTok) pour trouver ce qui vend le plus. Il insiste : « c'est professionnel, on a besoin que ça marche ».

Scénarios détaillés plan par plan : `concepts/SCENARIOS.md`. **Le client ne les a pas encore validés formellement.** Il ne s'est pas non plus prononcé sur la musique.

## 3. Où on en est

| Étape | État |
|---|---|
| Analyse du site (68 pages et 184 articles) | Faite : `bilan/ANALYSE_AMOS_NANCY.md` |
| Analyse TikTok (244 vidéos, 24 regardées image par image) | Faite : même fichier, et `bilan/tiktok_amos.csv` |
| **Relevé Instagram @amosschool_nancy** | **À FAIRE EN PREMIER** : `instagram/PROMPT_RELEVE_INSTAGRAM.md`, avec le Chrome du client connecté à Instagram (Claude in Chrome). Lecture seule |
| Intégrer Instagram dans l'analyse | À faire après le relevé |
| Scénarios des deux pubs | Écrits, à faire valider |
| Maquettes (storyboard illustré : images clés du motion design, vraies images pour le film) | À faire |
| Musique | À demander au client |
| Production des films | Plus tard |

## 4. Ce que la session cloud ne pouvait pas faire

- **Instagram** exige une connexion : depuis le cloud, le profil n'affiche que la page de connexion. Le contournement par la page d'intégration a été refusé par le contrôle de sécurité. D'où la nécessité d'une session sur l'ordinateur du client.
- **Remote Control** : une session cloud avec un dépôt GitHub attaché ne peut pas se connecter à l'ordinateur du client (« not_available »). C'est pour ça que le projet continue dans une session lancée sur son ordinateur, dans le clone local du dépôt.
- Les **vidéos TikTok téléchargées** ne sont pas dans le dépôt (droits et taille). Pour les récupérer : `pip install yt-dlp`, puis télécharge `https://www.tiktok.com/@amos.business.school/video/<ID>`. Les identifiants des vidéos les plus utiles sont listés plus bas.

## 5. Vidéos TikTok utiles (identifiants)

| ID | Contenu |
|---|---|
| 7621243757425380630 | **Nancy** : défi des étudiants devant le SLUC, l'ASNL, le VNVB, le Metz Handball et Koliseo (2 min 33, la pièce maîtresse) |
| 7706094799534820640 | **EP au FC Metz** : mascotte, billetterie, fan zone (59 s) |
| 7712840983880207638 | **FC Metz**, étudiants en tribune (10 s) |
| 7350714494919773473 | Masterclass Nancy × Un Bon Maillot (2024) |
| 7623092291187559702 | Meilleure promo d'AMOS (4,3 M de vues) : la recette à suivre |
| 7618644562709400854 | « Ne reproduisez pas ça chez vous » (1,2 M) |
| 7666072905633123606 | « Arrête de galérer avec Parcoursup » |
| 7665287283628789014 | Remise des diplômes au Parc des Princes |
| 7626416921696685334 | Cohésion (foot bulles, padel), Strasbourg |
| 7706447978336242966 | Présentation du Tour de France 2027 avec A.S.O. |
| 7704349112925179168 | Route du Rhum |
| 7666077688070753558 | Roland-Garros |
| 7605611645020196118 | Media Day du PSG Féminines |
| 7668348415104896278 | Masterclass France Judo |

Vidéo drone du campus de Nancy : https://www.youtube.com/watch?v=xZQSv925K9Q

## 6. Préférences du client (à respecter sans qu'il ait à les redire)

Elles viennent du projet Hexagoal : `guilhemm741-max/hexagoal-tv-production`, fichier `docs/PREFERENCES_CLIENT.md`. L'essentiel :

**Façon de travailler**
- Il écrit en français, souvent en dictée vocale : interprète les fautes avec bon sens (« Amos School-6 Nancy » = @amosschool_nancy).
- Il veut un agent **autonome, rapide, force de proposition**. Il s'agace quand on tourne en rond ou qu'on lui renvoie le travail : agis, ne lui donne pas une liste de solutions.
- Il veut **voir le résultat** dès qu'il est prêt.

**Montage**
- Un seul tempo par vidéo.
- Coupes sur les temps forts et les basses.
- Ne jamais couper une action au milieu.

**Textes**
- Discrets, petits, en pied d'image.
- Simple fondu, texte fixe.
- **Pas de tirets décoratifs**, **pas de point final**.

**Image**
- Du **réel** pour les films.
- Du **futuriste en verre liquide / glace** pour le motion design.
- Logos parfaitement nets, dans leurs couleurs d'origine, de taille égale entre partenaires.

**Musique** : c'est lui qui la choisit.

## 7. Charte AMOS (relevée sur leur site)

- **Couleurs** : vert `#18774A`, vert sapin `#00695B`, bleu nuit `#202060`, quasi-noir `#1B1319`, blanc.
- **Police** : Helvetica Neue (Light pour le texte, Medium pour les titres).
- **Logo** : « AMOS » en blanc sur pavé vert, suivi d'un ballon et de « Sport Business School ».
- **Signature** : « Toujours un coup d'avance sur le sport business ».

## 8. Message de démarrage pour la nouvelle session

```
Lis PASSATION.md, puis bilan/ANALYSE_AMOS_NANCY.md et concepts/SCENARIOS.md. Fais d'abord git pull sur la branche claude/fervent-lamport-oz1kqb. Ensuite, exécute instagram/PROMPT_RELEVE_INSTAGRAM.md avec mon Chrome connecté à Instagram, intègre le résultat dans l'analyse, pousse le tout, puis reprends la suite du projet.
```
