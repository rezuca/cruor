<p align="center">
  <img src="banner.png" alt="Cruor 1.0" width="100%" />
</p>

<p align="center">
  <a href="https://huggingface.co/rezuca/cruor-1.0"><img src="https://img.shields.io/badge/Hugging%20Face-rezuca%2Fcruor--1.0-e62243?style=flat-square" /></a>
  <a href="https://github.com/rezuca/cruor/releases/tag/v1.0.0"><img src="https://img.shields.io/badge/Release-v1.0.0-1e2430?style=flat-square" /></a>
  <img src="https://img.shields.io/badge/License-Apache%202.0-1e2430?style=flat-square" />
  <img src="https://img.shields.io/badge/Hardware-Tesla%20T4-1e2430?style=flat-square" />
  <img src="https://img.shields.io/badge/Languages-15%20Active-1e2430?style=flat-square" />
  <a href="https://instagram.com/rezucai"><img src="https://img.shields.io/badge/Instagram-@rezucai-1e2430?style=flat-square&logo=instagram&logoColor=white" /></a>
</p>

<p align="center">
  <b>Cruor 1.0</b> is an Apache 2.0 open-weight multilingual text-to-speech model built by <b>Rezuca</b>.<br/>
  Fine-tuned on a single <b>Tesla T4</b> from <b>Qwen3-TTS-12Hz-1.7B-Base</b>, pairing 10 built-in languages with balanced Indic and Arabic voice synthesis.
</p>

## Showcase

All samples below were generated directly by **Cruor 1.0** using recommended decoding (`temperature=0.4`, `top_p=0.85`, `repetition_penalty=1.05`, `subtalker_temperature=0.4`).

| Hindi (`24 kHz`) | Arabic (`24 kHz`) |
| :---: | :---: |
| [Listen — hindi.mp3](https://huggingface.co/rezuca/cruor-1.0/resolve/main/samples/hindi.mp3) | [Listen — arabic.mp3](https://huggingface.co/rezuca/cruor-1.0/resolve/main/samples/arabic.mp3) |

<p align="center"><sub>GitHub does not render inline audio players — tap a link above or play live on <a href="https://huggingface.co/rezuca/cruor-1.0">rezuca/cruor-1.0</a>.</sub></p>

## Model Overview

| Property | Value |
| --- | --- |
| Base Model | `Qwen/Qwen3-TTS-12Hz-1.7B-Base` |
| Parameters | ~1.7B (`talker` + 12.5 Hz speech tokenizer) |
| Sample Rate | 24 kHz mono |
| Codec Vocab | `3072` tokens (built-in max ID `2157`) |
| Registered Slots | `75` (`10` built-in + `65` custom `2200–2264`) |
| Active Languages | `15` (`10` built-in + `5` Cruor 1.0 trained) |
| License | Apache 2.0 |

## Languages

| Group | Languages | Token IDs |
| --- | --- | --- |
| Built-in (10) | English, Chinese, German, Spanish, French, Italian, Japanese, Korean, Portuguese, Russian | `2050–2071` |
| Trained in Cruor 1.0 (5) | Hindi, Bengali, Tamil, Telugu, Arabic | `2200, 2201, 2202, 2203, 2210` |
| Roadmap (Reserved) | Marathi, Urdu, Gujarati, Kannada, Malayalam, Punjabi & more (not yet trained) | `2204–2264` |

## Recommended Decoding

| Parameter | Value | Purpose |
| --- | --- | --- |
| `temperature` | `0.4` | Keeps speech crisp and prevents drift |
| `top_p` | `0.85` | Filters unstable codec tokens |
| `repetition_penalty` | `1.05` | Stops looping without hurting audio |
| `subtalker_temperature` | `0.4` | Stabilizes acoustic detail and clean EOS |
| `max_new_tokens` | `150–200` | Caps runaway tail silence |

## Quickstart

    git clone https://github.com/rezuca/cruor.git
    cd cruor && pip install -r requirements.txt
    python infer.py --lang hindi --text "नमस्ते, मैं क्रूओर हूँ।" --out out.wav

## Training Details

- **Dataset:** Balanced `4,400` clips streamed from `google/fleurs` (`24 kHz`, `1.5–14s`): `800` each for Hindi, Bengali, Tamil, Telugu, and Arabic + `400` English replay clips.
- **Optimization:** `1` epoch (`gradient_accumulation_steps=8` -> `550` optimizer updates), `AdamW8bit`, `lr=2e-6`, `weight_decay=0.0`, `mixed_precision="no"`, `torch.float16`, `sdpa`, gradient checkpointing enabled on a single Tesla T4.

## Responsible Use

Built for legitimate speech synthesis, accessibility, and creative audio workflows. Never clone or synthesize a real person's voice without consent.

## License

Released under **Apache 2.0**, inheriting from `Qwen/Qwen3-TTS-12Hz-1.7B-Base`.
