"""Rebuilds each archived document from its parts and compares it with the recorded SHA-256
of the original. Run from the repository root: python3 -I ARCHIVE/before-reorganisation/verify_archive.py"""
import json, hashlib, sys
m = json.load(open('ARCHIVE/before-reorganisation/manifest.json')); ok = True
for src, info in m['files'].items():
    text = ''
    for p in info['parts']:
        t = open(p).read()
        assert t.startswith('> **Historical archive.**'), p
        text += t[t.index('\n\n') + 2:]          # drop the one-line banner and the blank line after it
    good = hashlib.sha256(text.encode()).hexdigest() == info['sha256']
    ok &= good
    print(('identical  ' if good else 'DIFFERENT  ') + src, '-', len(info['parts']), 'part(s),', info['words'], 'words')
sys.exit(0 if ok else 1)
