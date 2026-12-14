"""Travail « transcrire » : sous-titres avec Whisper large-v3 (faster-whisper, MIT).

Champs : entree (vidéo ou son, ou liste), langue (fr par défaut ; "auto" pour détecter),
modele (large-v3 par défaut), mots_par_ligne (pour des sous-titres courts façon Reels, ex. 4).
Sorties par fichier : .srt, .txt, .json (segments avec horaires).
"""
import json

from commun import appareil, entrees, lire_travail

t, sortie = lire_travail()
from faster_whisper import WhisperModel  # noqa: E402

dev = appareil()
modele = WhisperModel(t.get('modele', 'large-v3'), device=dev, compute_type='float16' if dev == 'cuda' else 'int8')
langue = t.get('langue', 'fr')
mpl = t.get('mots_par_ligne')


def horaire(s):
    ms = int(round(s * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f'{h:02}:{m:02}:{s:02},{ms:03}'


for f in entrees(t):
    print(f'Transcription de {f} sur {dev}…')
    segs, info = modele.transcribe(str(f), language=None if langue == 'auto' else langue,
                                   vad_filter=True, word_timestamps=bool(mpl), beam_size=5)
    segs = list(segs)
    blocs = []
    if mpl:
        mots = [w for s in segs for w in (s.words or [])]
        for i in range(0, len(mots), int(mpl)):
            g = mots[i:i + int(mpl)]
            blocs.append((g[0].start, g[-1].end, ''.join(w.word for w in g).strip()))
    else:
        blocs = [(s.start, s.end, s.text.strip()) for s in segs]
    srt = '\n'.join(f'{i}\n{horaire(a)} --> {horaire(b)}\n{x}\n' for i, (a, b, x) in enumerate(blocs, 1))
    (sortie / f'{f.stem}.srt').write_text(srt, encoding='utf-8')
    (sortie / f'{f.stem}.txt').write_text('\n'.join(s.text.strip() for s in segs) + '\n', encoding='utf-8')
    (sortie / f'{f.stem}.json').write_text(json.dumps(
        {'langue': info.language, 'duree': info.duration,
         'segments': [{'debut': round(s.start, 2), 'fin': round(s.end, 2), 'texte': s.text.strip()} for s in segs]},
        ensure_ascii=False, indent=1), encoding='utf-8')
    print(f'  {len(segs)} segments, langue {info.language}, {info.duration:.0f} s')
