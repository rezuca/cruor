<p align="center">
  <img src="banner.png" alt="Cruor 1.0" width="100%" />
</p>

<p align="center">
  <a href="https://huggingface.co/rezuca/cruor-1.0"><img src="https://img.shields.io/badge/Hugging%20Face-rezuca%2Fcruor--1.0-e62243?style=flat-square" /></a>
  <img src="https://img.shields.io/badge/Release-v1.0.0-1e2430?style=flat-square" />
  <img src="https://img.shields.io/badge/License-Apache%202.0-1e2430?style=flat-square" />
  <img src="https://img.shields.io/badge/Hardware-Tesla%20T4-1e2430?style=flat-square" />
  <img src="https://img.shields.io/badge/Languages-15%20Active-1e2430?style=flat-square" />
</p>

<p align="center">
  <b>Cruor 1.0</b> is an Apache 2.0 open-weight multilingual text-to-speech model built by <b>Rezuca</b>.<br/>
  Fine-tuned on a single Tesla T4 from <b>Qwen3-TTS-12Hz-1.7B-Base</b>, pairing 10 built-in languages with Indic and Arabic voice synthesis.
</p>

## Showcase

All samples below were generated directly by **Cruor 1.0** using recommended decoding (`temperature=0.4`, `top_p=0.85`, `repetition_penalty=1.05`).

| Hindi — `24 kHz` | Arabic — `24 kHz` |
| :---: | :---: |
| [Play samples/hindi.mp3](samples/hindi.mp3) | [Play samples/arabic.mp3](samples/arabic.mp3) |

## Languages

- **Built-in (10):** English, Chinese, German, Spanish, French, Italian, Japanese, Korean, Portuguese, Russian
- **Trained in Cruor 1.0 (5):** Hindi (`2200`), Bengali (`2201`), Tamil (`2202`), Telugu (`2203`), Arabic (`2210`)
- **Reserved Roadmap Slots (`2204–2264`):** Pre-allocated in `config.json` and `cruor_languages.json` for future Cruor 1.x releases (not yet trained).

## Quickstart

    git clone https://github.com/rezuca/cruor.git
    cd cruor && pip install -r requirements.txt
    python infer.py --lang hindi --text "नमस्ते, मैं क्रूओर हूँ।" --out out.wav

## Training Summary

- **Dataset:** Balanced `4,400` clips streamed from `google/fleurs` (`800` each HI / BN / TA / TE / AR + `400` EN replay).
- **Optimization:** `1` epoch (`gradient_accumulation_steps=8`, `weight_decay=0.0`, `lr=2e-6`, `AdamW8bit`, `torch.float16`, `sdpa`).

## License

Released under **Apache 2.0**, inheriting from `Qwen/Qwen3-TTS-12Hz-1.7B-Base`.
