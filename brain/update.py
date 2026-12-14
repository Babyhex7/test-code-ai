"""FILE: brain/update.py - UPDATE ATURAN DARI CHAT (dengan persetujuan manusia).
ingest()   : model membaca chat dan mengusulkan perubahan (pending). rules.json TIDAK berubah.
validate() : tolak usulan yang menunjuk aturan tidak ada atau kutipan buktinya tidak ada di chat (anti-halusinasi).
approve()  : satu-satunya fungsi yang mengubah rules.json (hold = aturan ditahan, edit = tambah versi baru).
reject()   : tandai ditolak, tanpa perubahan. Usulan yang sudah diproses tidak bisa diproses lagi.
Usulan disimpan di data/proposals.json.
"""
import json
import re
from datetime import datetime

from . import llm, rules

PROPOSALS = "data/proposals.json"

PROMPT = """Kamu membaca potongan chat grup kerja untuk mencari KEPUTUSAN yang mengubah aturan. Kamu hanya mengusulkan, manusia yang menyetujui.
Usulan hanya dari pernyataan keputusan atau instruksi yang tegas. Pertanyaan, usul yang ditunda ("nanti dibahas"), konfirmasi, dan obrolan TIDAK jadi usulan: masukkan ke "ignored" dengan alasan.
Balas HANYA JSON:
{"proposals":[{"action":"edit|hold","target":"K..","new_text":"teks aturan lengkap setelah diubah (edit saja)","effective_from":"YYYY-MM-DD atau null","evidence":"kutipan PERSIS dari chat","speaker":"..","reason":".."}],
 "ignored":[{"line":"kutipan singkat","reason":".."}]}
hold = aturan tidak dipakai dulu. Tahun chat: %s.

ATURAN SAAT INI:
%s

CHAT:
%s"""


# Baca daftar usulan dari data/proposals.json.
def load_proposals():
    try:
        with open(PROPOSALS, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return {"proposals": [], "ignored": []}


# Simpan daftar usulan.
def save_proposals(p):
    with open(PROPOSALS, "w", encoding="utf-8") as f:
        json.dump(p, f, ensure_ascii=False, indent=1)


# Pisahkan usulan valid dari yang ditolak (aturan tak ada, bukti tidak ada di chat).
def validate(raw, chat_text, rule_ids):
    """Tolak usulan yang menunjuk aturan tidak ada, aksi aneh, atau kutipan bukti yang tidak ada di chat."""
    ok, bad = [], []
    for p in raw.get("proposals", []):
        err = None
        if p.get("action") not in ("edit", "hold"):
            err = "action tidak valid"
        elif p.get("target") not in rule_ids:
            err = "target aturan tidak ada"
        elif p["action"] == "edit" and not p.get("new_text"):
            err = "edit tanpa new_text"
        elif p.get("effective_from") and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", p["effective_from"]):
            err = "effective_from bukan ISO"
        elif not p.get("evidence") or p["evidence"] not in chat_text:
            err = "kutipan bukti tidak ditemukan di chat"
        (bad if err else ok).append({**p, "_error": err} if err else p)
    return ok, bad


# Kirim chat ke model untuk dijadikan usulan; rules.json tidak berubah.
def ingest(chat_path, model, cfg, year="2026"):
    chat_text = open(chat_path, encoding="utf-8").read()
    rl = rules.load()
    as_of = datetime.today().date().isoformat()
    msg, i, o = llm.chat(model, [{"role": "user", "content": PROMPT % (year, rules.render_for_prompt(rl, as_of), chat_text)}],
                         None, 0)
    raw = llm.parse_json(msg.get("content") or "") or {}
    return register(raw, chat_text, chat_path, [r["id"] for r in rl])


# Validasi hasil model lalu simpan usulan valid sebagai pending (U1, U2, ...).
def register(raw, chat_text, source, rule_ids):
    ok, bad = validate(raw, chat_text, set(rule_ids))
    store = {"proposals": [], "ignored": raw.get("ignored", []), "rejected_by_validator": bad}
    for n, p in enumerate(ok, 1):
        store["proposals"].append({"id": f"U{n}", "status": "pending", "source": source, **p})
    save_proposals(store)
    return store


# Cari usulan berdasar id.
def _find(store, pid):
    for p in store["proposals"]:
        if p["id"] == pid:
            return p
    raise SystemExit(f"usulan {pid} tidak ada")


# Setujui usulan: baru di sini rules.json berubah (hold atau versi baru).
def approve(pid, by):
    store = load_proposals()
    p = _find(store, pid)
    if p["status"] != "pending":
        raise SystemExit(f"{pid} sudah {p['status']}, tidak bisa diproses lagi")
    rl = rules.load()
    r = next(x for x in rl if x["id"] == p["target"])
    if p["action"] == "hold":
        r["status"] = "on_hold"
    else:
        r["versions"].append({"text": p["new_text"], "effective_from": p.get("effective_from"),
                              "note": f"disetujui {by} dari usulan {pid}: {p['evidence']}"})
    rules.save(rl)
    p.update(status="approved", approved_by=by, approved_at=datetime.now().isoformat(timespec="seconds"))
    save_proposals(store)
    return p


# Tolak usulan tanpa mengubah aturan.
def reject(pid, by):
    store = load_proposals()
    p = _find(store, pid)
    if p["status"] != "pending":
        raise SystemExit(f"{pid} sudah {p['status']}")
    p.update(status="rejected", approved_by=by)
    save_proposals(store)
    return p


# Kembalikan demo ke awal: hapus semua usulan dan kembalikan aturan ke versi awal (status active).
def reset():
    save_proposals({"proposals": [], "ignored": [], "rejected_by_validator": []})
    rl = rules.load()
    for r in rl:
        r["versions"] = r["versions"][:1]
        r["status"] = "active"
    rules.save(rl)
