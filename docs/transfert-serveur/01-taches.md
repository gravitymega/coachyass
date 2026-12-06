# Tâches faites pour Yassine

L'historique complet, session par session, du 10 août au 11 novembre 2026 est dans `contexte/historique-discussions.md`. Ce fichier résume par domaine et ajoute ce qui a suivi (12 novembre → 6 décembre 2026).

## Par domaine

### Sites web (Netlify, dépôt `gravitymega/coachyass`)
- **Gravity Coaching** (coaching.osmm-mtl.site) : réservation, prix 30 $ / 80 $ / 150 $, Vendredi Coaching, paiement Interac.
- **Gravity Basketball MTL** (gravity.osmm-mtl.site) : équipes, championnat, vidéos Instagram, Espace Joueurs, boutique ; nouveau design + YouTube + Boutique sur l'accueil (25 nov., PR #157).
- **OSMM** (osmm-mtl.site) : vitrine de l'organisme ; domaine et sous-domaines, DNS, SSL.
- **Pickup** : fermé le 30 septembre 2026 (page « Programme terminé »).
- **Dashboard admin** (Supabase) : équipes, partenaires, galerie, réservations, championnat, Espace Joueurs, Instagram (statistiques, publication, commentaires, DM).
- **gravity-mailer** : courriels via Brevo (Resend abandonné) + inscriptions Notion.
- **Ligue 3x3 du dimanche 14-15 ans** (hiver 2027) : page, affiches, story Instagram, certificat cadeau, kit d'impression, codes QR, bannière, liste des clubs jeunesse à contacter (PR #141 à #152).

### Outils
- **Art craft** (Worker Cloudflare `coachyass`) : montage vidéo/son/image dans le navigateur, Highlight Agent, analyse tactique, stats automatiques façon SportsVisio (highlight par joueur, page du match, PR #156), Vidéo IA gratuite, Gardien de chaîne YouTube.
- **Open Playbook** : bibliothèque libre de tactiques FR/EN, 1000 séances d'entraînement, vidéos animées avec voix, recherche, publication YouTube/Instagram quotidienne (Gravity Playbook).
- **Script Instagram** (6 déc., PR #158) : `scripts/instagram-heures.mjs`, analyse des réactions selon l'heure de publication.

### Équipes et organisation
- Gravity Prep : calendrier (8 matchs domicile / 8 extérieur), fiches joueurs, entente d'engagement, feuille partagée, billets.
- Location de gymnases : tarifs EMSB / CSSDM / LBPSB comparés, demande envoyée à la LBPSB (16 nov.).
- Marketing : Reels, branding, retouches photo, stratégie Instagram.

### Projets hors Gravity
- **Talent Perlé** (club de Karim) : site + formulaire Netlify Forms ; dashboard à configurer par Karim.
- **Jeu « L'Usine magique de Hbibiti »** (darija pour Ali et Asma) : ville 2D/3D, médina, profils et historique, **Dr Ali** (labo du Dr Harley, une mission par jour).
- Documentaire Gravity (privé), impression 3D (Bambu A1), Amazon vendeur, MoneyPrinterTurbo, studio de musique.

## Depuis le 12 novembre 2026

| Date | Travail |
|---|---|
| 12 nov. | Ligue 3x3 : liste des clubs jeunesse à contacter (PR #152) |
| 16 nov. | Location de gymnases (tarifs comparés, demande LBPSB) ; règle « cc mqtad9@hotmail.com » (PR #154) ; partie YouTube API (audit Gravity Playbook) |
| 25 nov. | Stats auto Art craft (PR #156) ; site Gravity : nouveau design, YouTube, Boutique, **Interac seulement / Zeffy retiré** (PR #157) |
| 6 déc. | Analyse des heures de publication Instagram : **reels importants entre 19 h et 21 h, stories le matin** ; script + mémoire (PR #158, fusionnée). Voir `contexte/instagram-heures-publication.md` |
| 6 déc. | Yassine a créé un nouveau compte Gmail qui contrôle aussi le serveur (adresse et rôle à préciser) ; préparation de ce zip |

## Points encore ouverts (à reprendre)

- **Nouveau compte Gmail** : noter l'adresse et ce qu'il contrôle.
- **Instagram** : relier @gravityplaybook à l'API Meta, puis relancer `node scripts/instagram-heures.mjs --api --vues` pour confirmer la règle 19 h – 21 h avec les vraies vues.
- harley-lab : authentifier Gmail dans `claude` (`/mcp`).
- Dr Ali / Hbibiti : secret `LABO_CODE` sur le Worker Cloudflare `jeu-hbibiti` ; relier ce Worker.
- Voix (session harley-lab) : choisir parmi les 4 essais, la langue, puis « GO ».
- Basketball Without Borders : rédiger ou non le courriel à NBA Africa / NBA Photos.
- PR #69 (Tableau tactique) et PR #97 (horaire piscine) : tester / fusionner.
- Documentaire : caméraman, formulaires d'autorisation vidéo des 15 joueurs.
- Fiche de Killian, tryout U15, descriptions YouTube, bio Instagram.
- Talent Perlé : dashboard Supabase à configurer par Karim.
- Location de gymnases : suivre la réponse de la LBPSB.

(Les points Zeffy de l'historique sont devenus sans objet : Zeffy a été retiré le 25 nov. 2026.)
