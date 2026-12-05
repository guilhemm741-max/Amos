# Relevé complet du compte Instagram @amosschool_nancy

À coller dans une session Claude Code lancée **sur ton ordinateur**, avec Chrome connecté à Instagram et l'extension Claude in Chrome active. Ne donne jamais ton mot de passe : la session utilise ton navigateur déjà connecté.

Avant de coller le prompt, dans un terminal :

```bash
git clone https://github.com/guilhemm741-max/Amos.git
cd Amos
git checkout claude/fervent-lamport-oz1kqb
claude
```

## Prompt à coller

```
Tu travailles dans le dépôt Amos, branche claude/fervent-lamport-oz1kqb. Objectif : relever ABSOLUMENT TOUTES les publications du compte Instagram https://www.instagram.com/amosschool_nancy/ pour une analyse marketing. Utilise mon navigateur Chrome, déjà connecté à Instagram (Claude in Chrome). Lecture seule : ne like rien, ne commente rien, ne suis personne, n'envoie aucun message.

1. Profil : relève le nom, la bio exacte, le lien, les nombres de publications, d'abonnés et d'abonnements, et les titres des stories à la une. Ouvre chaque story à la une et décris brièvement son contenu (thème, nombre de stories).

2. Toutes les publications de la grille, de la plus récente à la plus ancienne, en faisant défiler jusqu'en bas : ouvre chacune et relève
   - lien, date, type (reel, carrousel, photo) ;
   - légende complète, hashtags, comptes mentionnés ou identifiés ;
   - likes, commentaires, et vues pour les reels ;
   - ce qu'on voit, en 1 ou 2 phrases : lieu (campus, stade, ville), personnes (étudiants, intervenants, joueurs), événement, partenaire ou club visible, texte incrusté, ton ;
   - pour un carrousel, le nombre d'images et le contenu de chacune.

3. L'onglet Reels : relève les vues de chaque reel (elles s'affichent sur la vignette) et vérifie qu'aucun reel ne manque dans le relevé.

4. L'onglet « identifiée » (publications où le compte est identifié) : relève les 30 plus récentes de la même façon.

Écris le tout au fur et à mesure dans :
- instagram/profil.md : profil et stories à la une ;
- instagram/publications.csv, avec les colonnes : lien, date, type, likes, commentaires, vues, legende, hashtags, mentions, description_visuelle ;
- instagram/identifiees.csv, avec le même format.

Enregistre et fais un commit toutes les 30 publications, pour ne rien perdre. Va lentement, comme un humain, pour ne pas te faire bloquer par Instagram (quelques secondes entre deux publications). Si Instagram affiche une vérification ou une limite, arrête-toi, fais un commit et dis-le-moi.

À la fin : fais un commit avec le message « Relevé complet Instagram @amosschool_nancy », puis lance git push origin claude/fervent-lamport-oz1kqb. Dis-moi combien de publications tu as relevées sur le total affiché par le profil.
```

Une fois le push fait, la session cloud récupère les fichiers et fait l'analyse complète.
