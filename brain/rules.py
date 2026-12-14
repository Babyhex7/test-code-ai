"""FILE: brain/rules.py - ATURAN BERVERSI.
Baca/tulis data/rules.json (20 aturan K01-K20). Tiap aturan punya status (active/on_hold) dan daftar versi
teks dengan effective_from, jadi jawaban bisa sadar tanggal (mis. 20 menit -> 25 menit mulai 15 Des).
render_for_prompt mengubah aturan jadi teks yang disuntik ke model, jadi pengetahuan tidak ditanam di kode.
Yang menulis rules.json hanya update.approve().
"""
import hashlib
import json

PATH = "data/rules.json"


# Baca data/rules.json.
def load(path=PATH):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


# Tulis data/rules.json (hanya dipanggil saat approve).
def save(rules, path=PATH):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(rules, f, ensure_ascii=False, indent=1)


# Sidik jari file aturan, untuk membuktikan aturan tidak berubah sebelum approve.
def file_hash(path=PATH):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


# Teks aturan yang berlaku pada tanggal as_of.
def current_text(rule, as_of):
    """Versi terbaru yang effective_from-nya <= as_of (ISO)."""
    ok = [v for v in rule["versions"] if v["effective_from"] is None or v["effective_from"] <= as_of]
    return ok[-1]["text"] if ok else None


# Versi aturan yang baru berlaku setelah tanggal as_of.
def upcoming(rule, as_of):
    return [v for v in rule["versions"] if v["effective_from"] and v["effective_from"] > as_of]


# Ubah semua aturan jadi teks untuk prompt (tandai yang ditahan dan yang terjadwal).
def render_for_prompt(rules, as_of):
    lines = []
    for r in rules:
        head = f'[{r["id"]}] ({r["source"]}, {r["date"]})'
        if r["status"] == "on_hold":
            lines.append(f'{head} DITAHAN, jangan dijadikan dasar jawaban: {current_text(r, as_of)}')
            continue
        lines.append(f'{head} {current_text(r, as_of)}')
        for v in upcoming(r, as_of):
            lines.append(f'   Perubahan terjadwal mulai {v["effective_from"]}: {v["text"]}')
    return "\n".join(lines)
