#!/usr/bin/env node
// Analyse des heures de publication Instagram : quelles heures donnent le plus
// de réactions (likes + commentaires) et, si disponibles, de vues.
//
// Contexte et conclusions : docs/contexte/instagram-heures-publication.md
//
// Deux façons de l'utiliser (Node 18+, aucune dépendance) :
//
//   1) À partir d'un fichier JSON déjà exporté :
//        node scripts/instagram-heures.mjs publications.json
//      Le fichier peut être une liste de publications, ou une réponse de l'API
//      Graph ({ data: [...] }). Champs lus : timestamp (obligatoire),
//      like_count, comments_count, media_product_type, caption, permalink,
//      et facultativement views / reach (ou insights.data[]).
//
//   2) Directement depuis l'API Instagram (compte relié à une Page Facebook) :
//        META_PAGE_ACCESS_TOKEN=... node scripts/instagram-heures.mjs --api [--vues]
//      META_IG_USER_ID est facultatif (déduit de la Page sinon).
//      --vues : lit aussi les vues et la portée de chaque publication
//      (permission instagram_manage_insights ; un appel par publication).
//      Le jeton se met en variable d'environnement, jamais dans le code.
//
// Options :
//   --json            sortie JSON au lieu du rapport texte
//   --fuseau=Zone     fuseau horaire (défaut America/Montreal)
//   --sauver=f.json   enregistre les publications lues (pour relancer sans l'API)

const GRAPH = 'https://graph.facebook.com/' + (process.env.META_GRAPH_VERSION || 'v21.0');

// Créneaux utilisés dans l'analyse (heure locale, borne de fin exclue).
const CRENEAUX = [
  { nom: 'Nuit (0 h – 5 h)', de: 0, a: 5 },
  { nom: 'Matin (5 h – 11 h)', de: 5, a: 11 },
  { nom: 'Mi-journée (11 h – 17 h)', de: 11, a: 17 },
  { nom: 'Fin d’après-midi (17 h – 19 h)', de: 17, a: 19 },
  { nom: 'Soir (19 h – 22 h)', de: 19, a: 22 },
  { nom: 'Tard (22 h – 24 h)', de: 22, a: 24 },
];

const args = process.argv.slice(2);
const opt = (nom) => {
  const a = args.find((x) => x === `--${nom}` || x.startsWith(`--${nom}=`));
  if (!a) return undefined;
  return a.includes('=') ? a.slice(a.indexOf('=') + 1) : true;
};
const fuseau = opt('fuseau') || 'America/Montreal';

async function graph(chemin, params = {}) {
  const url = new URL(chemin.startsWith('http') ? chemin : `${GRAPH}/${chemin}`);
  for (const [k, v] of Object.entries(params)) url.searchParams.set(k, v);
  if (!url.searchParams.has('access_token')) {
    url.searchParams.set('access_token', process.env.META_PAGE_ACCESS_TOKEN);
  }
  const r = await fetch(url);
  const j = await r.json();
  if (j.error) throw new Error(`API Meta : ${j.error.message}`);
  return j;
}

async function lireDepuisApi(avecVues) {
  if (!process.env.META_PAGE_ACCESS_TOKEN) {
    throw new Error('META_PAGE_ACCESS_TOKEN manquant (variable d’environnement).');
  }
  let igId = process.env.META_IG_USER_ID;
  if (!igId) {
    const page = await graph('me', { fields: 'instagram_business_account' });
    igId = page.instagram_business_account?.id;
    if (!igId) throw new Error('Aucun compte Instagram professionnel relié à cette Page.');
  }
  const pubs = [];
  let res = await graph(`${igId}/media`, {
    fields: 'id,caption,media_type,media_product_type,permalink,timestamp,like_count,comments_count',
    limit: '100',
  });
  for (;;) {
    pubs.push(...(res.data || []));
    if (!res.paging?.next) break;
    res = await graph(res.paging.next);
  }
  if (avecVues) {
    for (const p of pubs) {
      // « views » remplace « plays » / « impressions » depuis 2025 ; on ignore
      // les publications pour lesquelles Meta ne donne pas la statistique.
      try {
        const ins = await graph(`${p.id}/insights`, { metric: 'views,reach' });
        for (const m of ins.data || []) p[m.name] = m.values?.[0]?.value ?? m.total_value?.value;
      } catch { /* statistique indisponible pour ce type de publication */ }
    }
  }
  return pubs;
}

function normaliser(p) {
  const vues = p.views ?? p.video_views ?? p.plays
    ?? p.insights?.data?.find((m) => m.name === 'views')?.values?.[0]?.value;
  return {
    date: new Date(p.timestamp),
    likes: Number(p.like_count) || 0,
    commentaires: Number(p.comments_count) || 0,
    vues: vues != null ? Number(vues) : null,
    type: p.media_product_type || p.media_type || '',
    titre: (p.caption || '').split('\n')[0].slice(0, 50),
    lien: p.permalink || '',
  };
}

const formatHeure = new Intl.DateTimeFormat('en-CA', { hour: 'numeric', hourCycle: 'h23', timeZone: fuseau });
const heureLocale = (d) => Number(formatHeure.formatToParts(d).find((x) => x.type === 'hour').value);
const moyenne = (t) => (t.length ? t.reduce((s, x) => s + x, 0) / t.length : null);
const mediane = (t) => {
  if (!t.length) return null;
  const s = [...t].sort((a, b) => a - b);
  const m = Math.floor(s.length / 2);
  return s.length % 2 ? s[m] : (s[m - 1] + s[m]) / 2;
};
const arr = (x) => (x == null ? '—' : String(Math.round(x)));

function statistiques(groupe, exceptions) {
  const likes = groupe.map((p) => p.likes);
  const sansExc = groupe.filter((p) => !exceptions.has(p)).map((p) => p.likes);
  const vues = groupe.filter((p) => p.vues != null).map((p) => p.vues);
  return {
    publications: groupe.length,
    likesMoyenne: moyenne(likes),
    likesMediane: mediane(likes),
    likesMoyenneSansExceptions: moyenne(sansExc),
    commentairesMoyenne: moyenne(groupe.map((p) => p.commentaires)),
    vuesMoyenne: moyenne(vues),
  };
}

function analyser(pubs) {
  const valides = pubs.filter((p) => !Number.isNaN(p.date.getTime()));
  valides.forEach((p) => { p.heure = heureLocale(p.date); });
  // Exception (publication virale) : plus de 5 fois la médiane des likes.
  const med = mediane(valides.map((p) => p.likes)) || 0;
  const exceptions = new Set(valides.filter((p) => med > 0 && p.likes > 5 * med));

  const parCreneau = CRENEAUX.map((c) => ({
    creneau: c.nom,
    ...statistiques(valides.filter((p) => p.heure >= c.de && p.heure < c.a), exceptions),
  })).filter((c) => c.publications > 0);

  const parHeure = [];
  for (let h = 0; h < 24; h++) {
    const g = valides.filter((p) => p.heure === h);
    if (g.length) parHeure.push({ heure: h, ...statistiques(g, exceptions) });
  }
  // Heures fiables = au moins 3 publications.
  const fiables = parHeure.filter((h) => h.publications >= 3);
  const tri = (cle) => [...fiables].sort((a, b) => b[cle] - a[cle]);

  return {
    fuseau,
    total: valides.length,
    medianeLikes: med,
    exceptions: [...exceptions].map((p) => ({ heure: p.heure, likes: p.likes, titre: p.titre, lien: p.lien })),
    parCreneau,
    parHeure,
    meilleureHeure: tri('likesMoyenneSansExceptions')[0] || null,
    pireHeure: tri('likesMoyenneSansExceptions').at(-1) || null,
    meilleurCreneau: [...parCreneau].sort((a, b) => b.likesMoyenneSansExceptions - a.likesMoyenneSansExceptions)[0] || null,
  };
}

function rapport(r) {
  const l = [];
  l.push(`Analyse de ${r.total} publications (heure de ${r.fuseau})`);
  l.push(`Médiane : ${arr(r.medianeLikes)} likes par publication`);
  if (r.exceptions.length) {
    l.push('Exceptions virales (plus de 5× la médiane, retirées de la colonne « sans exc. ») :');
    for (const e of r.exceptions) l.push(`  - ${e.heure} h : ${e.likes} likes « ${e.titre} » ${e.lien}`);
  }
  l.push('');
  l.push(`${'Par créneau'.padEnd(31)} pubs  likes moy.  sans exc.  médiane  comm.   vues`);
  for (const c of r.parCreneau) {
    l.push(`${c.creneau.padEnd(31).slice(0, 31)} ${String(c.publications).padStart(3)}  ${arr(c.likesMoyenne).padStart(9)}  ${arr(c.likesMoyenneSansExceptions).padStart(9)}  ${arr(c.likesMediane).padStart(7)}  ${arr(c.commentairesMoyenne).padStart(5)}  ${arr(c.vuesMoyenne).padStart(5)}`);
  }
  l.push('');
  l.push('Par heure   pubs  likes moy.  sans exc.  vues');
  for (const h of r.parHeure) {
    l.push(`${String(h.heure).padStart(2)} h      ${String(h.publications).padStart(4)}  ${arr(h.likesMoyenne).padStart(9)}  ${arr(h.likesMoyenneSansExceptions).padStart(9)}  ${arr(h.vuesMoyenne).padStart(5)}`);
  }
  l.push('');
  if (r.meilleurCreneau) l.push(`Meilleur créneau : ${r.meilleurCreneau.creneau}`);
  if (r.meilleureHeure) l.push(`Meilleure heure (≥ 3 pubs) : ${r.meilleureHeure.heure} h (${arr(r.meilleureHeure.likesMoyenneSansExceptions)} likes en moyenne)`);
  if (r.pireHeure) l.push(`Pire heure (≥ 3 pubs) : ${r.pireHeure.heure} h (${arr(r.pireHeure.likesMoyenneSansExceptions)} likes en moyenne)`);
  return l.join('\n');
}

async function main() {
  let brutes;
  if (opt('api')) {
    brutes = await lireDepuisApi(Boolean(opt('vues')));
  } else {
    const fichier = args.find((a) => !a.startsWith('--'));
    if (!fichier) {
      console.error('Usage : node scripts/instagram-heures.mjs publications.json  |  --api [--vues]');
      process.exit(1);
    }
    const { readFile } = await import('node:fs/promises');
    const j = JSON.parse(await readFile(fichier, 'utf8'));
    brutes = Array.isArray(j) ? j : j.data || j.media?.data || j.media || [];
  }
  const sauver = opt('sauver');
  if (typeof sauver === 'string') {
    const { writeFile } = await import('node:fs/promises');
    await writeFile(sauver, JSON.stringify(brutes, null, 2));
  }
  const r = analyser(brutes.map(normaliser));
  console.log(opt('json') ? JSON.stringify(r, null, 2) : rapport(r));
}

main().catch((e) => { console.error(e.message); process.exit(1); });
