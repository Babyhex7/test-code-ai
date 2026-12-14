"""FILE: brain/llm.py - KLIEN MODEL.
Pemanggil API gaya OpenAI (/chat/completions) tanpa library tambahan. Cocok untuk OpenRouter, Gemini, Groq, Ollama.
Model, base_url, dan nama env API key dibaca dari config/models.json, jadi ganti model = ganti 1 baris config.
parse_json: mengambil objek JSON dari balasan model (boleh dibungkus ```).
"""
import json
import os
import urllib.error
import urllib.request


# Muat file .env sederhana (tanpa dependency) ke os.environ jika ada.
def _load_dotenv(path=".env"):
    if not os.path.isfile(path):
        return
    with open(path, encoding="utf-8") as f:
        for line in f:
            s = line.strip()
            if not s or s.startswith("#") or "=" not in s:
                continue
            if s.startswith("export "):
                s = s[7:].strip()
            k, v = s.split("=", 1)
            k, v = k.strip(), v.strip().strip("\"'")
            if k:
                os.environ.setdefault(k, v)


# Baca config/models.json.
def load_config(path="config/models.json"):
    _load_dotenv()
    with open(path, encoding="utf-8") as f:
        return json.load(f)


# Ambil setelan satu model berdasar nama (murah/kuat).
def get_model(cfg, name):
    for m in cfg["models"]:
        if m["name"] == name:
            return m
    raise SystemExit(f"model '{name}' tidak ada di config/models.json")


# Kirim pesan ke API model; kembalikan balasan + jumlah token masuk/keluar.
def chat(m, messages, tools=None, temperature=0.2):
    if not m["model"]:
        raise SystemExit(f"field 'model' untuk '{m['name']}' masih kosong di config/models.json")
    key = os.environ.get(m["api_key_env"])
    if not key and "localhost" not in m["base_url"]:
        raise SystemExit(f"env {m['api_key_env']} belum di-set")
    body = {"model": m["model"], "messages": messages, "temperature": temperature}
    if tools:
        body["tools"] = [{"type": "function", "function": t} for t in tools]
    req = urllib.request.Request(m["base_url"].rstrip("/") + "/chat/completions",
                                 data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json", "Authorization": f"Bearer {key or 'none'}", "User-Agent": "curl/8.0"})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            out = json.load(r)
    except urllib.error.HTTPError as e:
        raise SystemExit(f"HTTP {e.code} dari {m['base_url']}: {e.read().decode()[:300]}")
    u = out.get("usage") or {}
    return out["choices"][0]["message"], u.get("prompt_tokens", 0), u.get("completion_tokens", 0)


# Ambil objek JSON dari teks balasan model.
def parse_json(text):
    """Ambil objek JSON pertama dari balasan model (boleh dibungkus ```)."""
    s = text.strip()
    a, b = s.find("{"), s.rfind("}")
    if a < 0 or b < a:
        return None
    try:
        return json.loads(s[a:b + 1])
    except json.JSONDecodeError:
        return None
