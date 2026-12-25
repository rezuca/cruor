import argparse, json, soundfile as sf, torch
from huggingface_hub import hf_hub_download
from qwen_tts import Qwen3TTSModel

REPO = "rezuca/cruor-1.0"
def main():
    p = argparse.ArgumentParser(description="Cruor 1.0 CLI")
    p.add_argument("--text", required=True)
    p.add_argument("--lang", default="hindi")
    p.add_argument("--out", default="cruor_out.wav")
    p.add_argument("--temp", type=float, default=0.4)
    p.add_argument("--max_tokens", type=int, default=200)
    a = p.parse_args()
    cfg = json.loads(open(hf_hub_download(REPO, "config.json")).read())
    spk = list(cfg["talker_config"]["spk_id"].keys())[0]
    dev = "cuda:0" if torch.cuda.is_available() else "cpu"
    dt = torch.float16 if dev.startswith("cuda") else torch.float32
    m = Qwen3TTSModel.from_pretrained(REPO, dtype=dt, device_map=dev)
    w, sr = m.generate_custom_voice(
        text=a.text, language=a.lang.lower(), speaker=spk,
        temperature=a.temp, top_p=0.85, repetition_penalty=1.05,
        subtalker_temperature=a.temp, max_new_tokens=a.max_tokens)
    sf.write(a.out, w[0], sr)
    print(f"Saved {a.out} ({len(w[0])/sr:.2f}s)")
if __name__ == "__main__": main()
