# Outils de travail et accès

**Aucune valeur secrète dans ce fichier** : seulement les noms des variables et où elles vivent. Les valeurs restent dans Netlify / Cloudflare / les comptes de Yassine.

## Comptes et services

| Service | Ce qu'il contrôle | Compte / remarque |
|---|---|---|
| GitHub | Dépôt `gravitymega/coachyass` (tout le code, `main` = en ligne) | Organisation `gravitymega` |
| Netlify | Sites Coaching, Pickup, OSMM, Gravity MTL, Dashboard, gravity-mailer, Talent Perlé | Plan gratuit |
| Cloudflare | Workers `coachyass` (Art craft) et `jeu-hbibiti`, KV `art-craft-chaine` | Sous-domaine `moqtad6.workers.dev`, plan gratuit |
| Supabase | Projet `aevoulzotvmnrnclfuek` (ca-central-1) : Dashboard + Gravity MTL | Compte `ballerz1514@gmail.com` |
| Notion | Réservations, « Inscription GRAV » | |
| Brevo | Envoi des courriels (gravity-mailer) | Plan gratuit |
| Gmail | Courriels, FormSubmit vers `moqtad6@gmail.com` | cc permanent `mqtad9@hotmail.com` |
| Meta / Instagram | @gravitybasketball_mtl (relié) ; @gravityplaybook (pas encore) | Jeton de Page longue durée |
| YouTube | Chaîne Gravity Playbook (@gravityplaybook) | OAuth (Art craft, Open Playbook) |
| Domaine | `osmm-mtl.site` et sous-domaines | DNS Netlify |
| **Nouveau compte Gmail** | Contrôle aussi le serveur | **Adresse et rôle à préciser** |

## Variables secrètes (noms seulement)

- **Netlify `gravity-admin-dashboard`** : `META_PAGE_ACCESS_TOKEN`, `META_IG_USER_ID` (optionnel), `SUPABASE_SERVICE_ROLE_KEY`, `PRINTIFY_API_TOKEN`, `PRINTIFY_SHOP_ID`, `BREVO_API_KEY`, `MAILER_SERVER_KEY`.
- **Netlify `gravity-mailer`** : `BREVO_API_KEY`, `NOTION_TOKEN`, `MAILER_SERVER_KEY`, `MAILER_SHARED_KEY`.
- **Cloudflare `coachyass` (Art craft)** : `GEMINI_API_KEY` (IA gratuite), Workers AI en secours, `GOOGLE_CLIENT_ID`, `HF_TOKEN`, `ROBOFLOW_API_KEY`, `BREVO_API_KEY`, `YT_CLIENT_ID` / `YT_CLIENT_SECRET` / `YT_REFRESH_TOKEN` (Gardien de chaîne), KV `CHAINE`.
- **Secrets GitHub Actions** (publication Open Playbook / Gravity Playbook) : `YT_*` et jetons Instagram, voir `contexte/open-playbook.md`.
- **Talent Perlé** : `SUPABASE_SERVICE_ROLE_KEY` de son propre Supabase (celui de Karim).
- **Cloudflare `jeu-hbibiti`** : `LABO_CODE` (à créer).
- **Retirés** : `RESEND_API_KEY` (Resend abandonné), `ZEFFY_*` (Zeffy retiré le 25 nov. 2026). **Interdit sans accord** : `ANTHROPIC_API_KEY` (payant).

Le détail exact par service est dans `contexte/backends.md`, `contexte/art-craft.md`, `contexte/aucun-frais-ia-gratuites.md` et `contexte/meta-instagram.md`.

## Façon de travailler

1. Une branche par changement, puis une Pull Request (brouillon) sur GitHub.
2. Netlify et Cloudflare créent un aperçu de la PR ; vérifier qu'il se construit.
3. Fusion dans `main` **seulement quand Yassine le demande** = mise en ligne.
4. Après un changement important : mettre à jour le fichier de `docs/contexte/` concerné (et le tableau de `CLAUDE.md`).
5. Tout nouveau dossier privé à la racine : l'ajouter à `_redirects` (`/dossier/*  /404  404!`), car le site Coaching publie la racine du dépôt.

## Scripts utiles

- `scripts/instagram-heures.mjs` : analyse des heures de publication Instagram (`node scripts/instagram-heures.mjs publications.json` ou `--api --vues` avec `META_PAGE_ACCESS_TOKEN` en variable d'environnement).
