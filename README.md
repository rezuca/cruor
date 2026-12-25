<p align="center">
  <img src="Banner.png" alt="Cruor 1.0" width="100%" />
</p>

<p align="center">
  <a href="https://huggingface.co/rezuca/cruor-1.0"><img src="https://img.shields.io/badge/Hugging%20Face-rezuca%2Fcruor--1.0-e62243?style=flat-square" /></a>
  <a href="https://github.com/rezuca/cruor/releases/tag/v1.0.0"><img src="https://img.shields.io/badge/Release-v1.0.0-1e2430?style=flat-square" /></a>
  <img src="https://img.shields.io/badge/License-Apache%202.0-1e2430?style=flat-square" />
  <img src="https://img.shields.io/badge/Hardware-Tesla%20T4-1e2430?style=flat-square" />
  <img src="https://img.shields.io/badge/Languages-15%20Active-1e2430?style=flat-square" />
</p>

<p align="center">
  <b>Cruor 1.0</b> is an Apache 2.0 open-weight multilingual text-to-speech model built by <b>Rezuca</b>
  <a href="https://instagram.com/rezucai"><img src="assets/instagram.svg" alt="Instagram" width="15" height="15" align="absmiddle" /></a>.<br/>
  Fine-tuned on a single <b>Tesla T4</b> from <b>Qwen3-TTS-12Hz-1.7B-Base</b>, pairing 10 built-in languages with balanced Indic and Arabic voice synthesis at <b>24 kHz</b>.
</p>

## Why Cruor 1.0

- **15 active languages out of the box** — preserves all 10 built-in languages (`en, zh, de, es, fr, it, ja, ko, pt, ru`) while adding balanced **Hindi, Bengali, Tamil, Telugu, and Arabic** coverage.
- **Stable single-T4 `fp16` training** — uses `AdamW8bit`, `gradient_accumulation_steps=8`, `weight_decay=0.0`, `sdpa`, and gradient checkpointing to prevent logit drift and EOS collapse.
- **Balanced language budgeting** — trains every new language with equal `800`-clip supervision plus `400` English replay clips (`~100` optimizer updates per language) so no language falls behind.
- **Clean 24 kHz decoding** — tuned defaults (`temperature=0.4`, `top_p=0.85`, `repetition_penalty=1.05`, `subtalker_temperature=0.4`) keep pacing crisp with reliable end-of-speech stops.
- **Future-ready language map** — `config.json` and `cruor_languages.json` pre-allocate custom token IDs `2200–2264` (75 total slots) so upcoming Cruor 1.x checkpoints stay backward-compatible.

## Model & Training Details

| Metric | Value |
| --- | --- |
| Model Weights | `rezuca/cruor-1.0` |
| Base Model | `Qwen/Qwen3-TTS-12Hz-1.7B-Base` (~1.7B params, 12.5 Hz codec) |
| Training Dataset | `google/fleurs` (24 kHz, 1.5–14s clips, read speech) |
| Dataset Split | `4,400` balanced clips (`800` each HI/BN/TA/TE/AR + `400` EN replay) |
| Training Run | `1` epoch (`550` optimizer updates, `grad_accum=8`, `lr=2e-6`) |
| Precision & Memory | `torch.float16`, `mixed_precision="no"`, `AdamW8bit`, `sdpa` |
| Output Format | 24 kHz mono WAV |
| Active Languages | `15` (`10` built-in + `5` newly trained) |
| Reserved Slots | `2204–2264` (`60` pre-allocated, not yet trained) |

## Language Support

| Group | Languages | Token IDs |
| --- | --- | --- |
| Built-in (10) | English, Chinese, German, Spanish, French, Italian, Japanese, Korean, Portuguese, Russian | `2050–2071` |
| Trained in Cruor 1.0 (5) | Hindi, Bengali, Tamil, Telugu, Arabic | `2200, 2201, 2202, 2203, 2210` |
| Roadmap (Reserved) | Marathi, Urdu, Gujarati, Kannada, Malayalam, Punjabi & more | `2204–2264` |

## Recommended Decoding

| Parameter | Default | Purpose |
| --- | --- | --- |
| `temperature` | `0.4` | Keeps speech crisp and prevents drift |
| `top_p` | `0.85` | Filters unstable codec tokens |
| `repetition_penalty` | `1.05` | Stops looping without degrading audio |
| `subtalker_temperature` | `0.4` | Stabilizes acoustic detail and clean EOS |
| `max_new_tokens` | `150–200` | Caps runaway tail silence |

## Quick Start

    git clone https://github.com/rezuca/cruor.git
    cd cruor && pip install -r requirements.txt
    python infer.py --lang hindi --text "नमस्ते, मैं क्रूओर हूँ।" --out out.wav

Python API:

    import json, soundfile as sf, torch
    from huggingface_hub import hf_hub_download
    from qwen_tts import Qwen3TTSModel

    REPO = "rezuca/cruor-1.0"
    cfg = json.loads(open(hf_hub_download(REPO, "config.json")).read())
    spk = list(cfg["talker_config"]["spk_id"].keys())[0]
    model = Qwen3TTSModel.from_pretrained(REPO, dtype=torch.float16, device_map="cuda:0")
    wavs, sr = model.generate_custom_voice(
        text="مرحباً، أنا كرور. هذا اختبار للصوت العربي.",
        language="arabic", speaker=spk,
        temperature=0.4, top_p=0.85, repetition_penalty=1.05,
        subtalker_temperature=0.4, max_new_tokens=200,
    )
    sf.write("out.wav", wavs[0], sr)

## Repository Structure

    cruor/
    ├── assets/
    │   └── instagram.svg      # Inline Instagram icon
    ├── Banner.png             # 1493x640 README hero banner
    ├── infer.py               # CLI inference wrapper
    ├── requirements.txt       # Python dependencies
    └── README.md              # Project documentation

## License & Attribution

Cruor 1.0 is released under the **Apache 2.0 License**.

- **Base Model Attribution:** Fine-tuned from [`Qwen/Qwen3-TTS-12Hz-1.7B-Base`](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base) (Apache 2.0). Not affiliated with or officially endorsed by Qwen / Alibaba Cloud.
- **Dataset Attribution:** Training clips streamed from [`google/fleurs`](https://huggingface.co/datasets/google/fleurs).
- **Responsible Use:** Never clone or synthesize a real person's voice without their consent.
