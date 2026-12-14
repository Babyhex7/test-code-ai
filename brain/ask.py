"""FILE: brain/ask.py - TANYA JAWAB.
ask(): susun prompt (instruksi umum + aturan aktif dari rules.json + tanggal hari ini), kirim pertanyaan ke model,
jalankan tool yang diminta model (brain/tools.py) sampai model memberi jawaban akhir.
Output: {verdict: answer|conflict|ambiguous|unknown, answer, sources, tokens_in, tokens_out}.
"""
import json
from datetime import date

from . import llm, rules
from .tools import TOOL_SPECS, Data, call_tool

SYSTEM = """Kamu asisten internal tim. Jawab HANYA dari ATURAN di bawah dan hasil tool data. Bahasa Indonesia, singkat.
- Setiap jawaban menyebut sumbernya: nomor aturan (K..), ID murid (M..), ID pembayaran (P..).
- Jawaban tidak ada di aturan/data: verdict "unknown", katakan tidak tahu. Jangan mengarang.
- Dua aturan aktif saling bertentangan: verdict "conflict", sebut kedua aturan dan isinya.
- Data ambigu (tool mengembalikan beberapa kandidat atau not_found): verdict "ambiguous" (atau "unknown" bila tidak ada kandidat), sebut kemungkinannya, jangan memilih diam-diam.
- Hitungan dan daftar murid: pakai tool list_students, jangan menghitung sendiri.
- Aturan bertanda DITAHAN tidak boleh dijadikan dasar jawaban. Perhatikan 'Perubahan terjadwal' dan tanggal hari ini.
- Jangan menulis nomor HP lengkap.
Balas HANYA satu objek JSON: {"verdict":"answer|conflict|ambiguous|unknown","answer":"...","sources":["K01","M03"]}

Hari ini: %s
ATURAN:
%s"""



# Tanya satu pertanyaan ke model; jalankan tool yang diminta sampai ada jawaban akhir (JSON).
def ask(question, model, cfg, as_of=None, data=None, rules_data=None, max_rounds=6):
    as_of = as_of or date.today().isoformat()
    data = data or Data()
    rl = rules_data if rules_data is not None else rules.load()
    msgs = [{"role": "system", "content": SYSTEM % (as_of, rules.render_for_prompt(rl, as_of))},
            {"role": "user", "content": question}]
    tin = tout = 0
    for _ in range(max_rounds):
        msg, i, o = llm.chat(model, msgs, TOOL_SPECS, cfg.get("temperature", 0.2))
        tin += i; tout += o
        calls = msg.get("tool_calls") or []
        if not calls:
            res = llm.parse_json(msg.get("content") or "") or {"verdict": "error", "answer": msg.get("content"), "sources": []}
            return {**res, "tokens_in": tin, "tokens_out": tout}
        msgs.append(msg)
        for c in calls:
            try:
                out = call_tool(data, c["function"]["name"], json.loads(c["function"]["arguments"] or "{}"))
            except Exception as e:  # argumen salah dari model: kembalikan error, biar model memperbaiki
                out = {"error": str(e)}
            msgs.append({"role": "tool", "tool_call_id": c["id"], "content": json.dumps(out, ensure_ascii=False)})
    return {"verdict": "error", "answer": "melebihi batas putaran tool", "sources": [], "tokens_in": tin, "tokens_out": tout}
