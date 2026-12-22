#!/usr/bin/env python3
"""Speech to text on this computer with Whisper. Nothing is uploaded; the model downloads once.
  transcribe.py voice-note.m4a                   print the text (voice messages)
  transcribe.py video.mp4 --words words.json     also save [[word, start, end], ...] for captions
  transcribe.py final.mp4 --compare words.json   check that no spoken word was lost in the edit"""
import argparse, difflib, json, re, sys, warnings

warnings.filterwarnings('ignore')
ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument('file')
ap.add_argument('--words')
ap.add_argument('--compare')
ap.add_argument('--model', default='base', help='base is quick; small or medium hears names better')
ap.add_argument('--language')
a = ap.parse_args()
try:
    import whisper
except ImportError:
    sys.exit('Whisper is missing. Run doctor.py for the install command.')
r = whisper.load_model(a.model).transcribe(a.file, word_timestamps=bool(a.words), language=a.language, fp16=False)
if a.words:
    W = [[w['word'].strip(), round(float(w['start']), 2), round(float(w['end']), 2)] for s in r['segments'] for w in s['words'] if w['word'].strip()]
    with open(a.words, 'w', encoding='utf-8') as f:
        json.dump(W, f, ensure_ascii=False)
    print(f'{len(W)} words -> {a.words}')
if a.compare:
    def n(t):
        return re.findall(r"[\w']+", t.lower())
    with open(a.compare, encoding='utf-8') as f:
        A = n(' '.join(w[0] for w in json.load(f)))
    B = n(r['text'])
    print(f'{len(A)} words expected, {len(B)} heard')
    for op, i, j, k, l in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes():
        if op != 'equal':
            print(f"  {op}: expected '{' '.join(A[i:j])}' heard '{' '.join(B[k:l])}'")
    print('Listen to each difference before calling it a fault: the recogniser also mishears numbers and names.')
else:
    print(r['text'].strip())
