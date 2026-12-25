<p align="center"><img src="banner.png" alt="Cruor" width="420" /></p>
<h1 align="center">CRUOR</h1>
<p align="center">Open-weight multilingual TTS built on Qwen3-TTS-12Hz-1.7B-Base (Apache 2.0).</p>
<p align="center"><a href="https://huggingface.co/rezuca/cruor-1.0"><img src="https://img.shields.io/badge/Hugging%20Face-rezuca%2Fcruor--1.0-e62243?style=for-the-badge&logo=huggingface&logoColor=white" /></a> <img src="https://img.shields.io/badge/License-Apache%202.0-111111?style=for-the-badge" /> <img src="https://img.shields.io/badge/Languages-15%20Active-111111?style=for-the-badge" /></p>

## Audio Samples
- Hindi: [samples/hindi.mp3](samples/hindi.mp3)
- Arabic: [samples/arabic.mp3](samples/arabic.mp3)

## Languages
- Built-in (10): English, Chinese, German, Spanish, French, Italian, Japanese, Korean, Portuguese, Russian
- Trained in Cruor 1.0 (5): Hindi (2200), Bengali (2201), Tamil (2202), Telugu (2203), Arabic (2210)
- Reserved slots (2204-2264): Pre-allocated for future Cruor 1.x releases (not yet trained)

## Quickstart
    git clone https://github.com/rezuca/cruor.git
    cd cruor && pip install -r requirements.txt
    python infer.py --lang hindi --text "नमस्ते, मैं क्रूओर हूँ।" --out out.wav

## Training & License
Balanced 4,400 clips from google/fleurs (800 each HI/BN/TA/TE/AR + 400 EN replay), 1 epoch, grad_accum=8, weight_decay=0.0, lr=2e-6, AdamW8bit, fp16, sdpa on a single Tesla T4. Released under Apache 2.0.
