#!/usr/bin/env python3
"""Assemble self-contained v3.0 index.html with 18 embedded Mandarin voiceover clips."""
import json
import os

ROOT = "/Users/hupeng/.gemini/antigravity/scratch/math-unit6-demo"
TPL = os.path.join(ROOT, "src", "template.html")
VOICES = os.path.join(ROOT, "build_voice", "voices_b64.json")
OUT = os.path.join(ROOT, "index.html")

voices = json.load(open(VOICES, "r", encoding="utf-8"))
expected = [f"kp{k}_s{s}" for k in range(1, 7) for s in range(1, 4)]
for key in expected:
    assert key in voices and len(voices[key]) > 200, f"Missing voice key: {key}"

tpl = open(TPL, "r", encoding="utf-8").read()
assert "__VOICE_B64_JSON__" in tpl
html = tpl.replace("__VOICE_B64_JSON__", json.dumps(voices, ensure_ascii=False))
open(OUT, "w", encoding="utf-8").write(html)
print(f"Built {OUT}: {os.path.getsize(OUT)/1024:.1f} KB (embedded {len(voices)} Mandarin voiceover clips)")
