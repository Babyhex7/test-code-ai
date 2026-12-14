"""FILE: brain/evalrun.py - PENGUKUR AKURASI DAN BIAYA.
grade(): jawaban dinilai benar jika verdict sama dengan golden, semua sumber wajib dikutip, kata kunci ada,
dan tidak mengutip sumber terlarang. Otomatis, tanpa LLM judge.
run(): 21 soal (data/questions.json) x N run x tiap model; jawaban mentah dicatat ke results/runs.jsonl.
render(): tabel hasil (akurasi per run + biaya per 1.000 soal dari token x harga di config).
"""
import json
from datetime import datetime

from . import llm
from .ask import ask


# Nilai satu jawaban terhadap golden answer: verdict, sumber, fakta kunci, sumber terlarang.
def grade(q, res):
    """Benar jika verdict sama, semua sumber wajib dikutip, tiap kelompok fakta ada, dan tidak ada sumber terlarang."""
    text = (res.get("answer") or "").lower()
    cited = set(res.get("sources") or [])
    checks = {
        "verdict": res.get("verdict") == q["verdict"],
        "sources": set(q["sources"]) <= cited,
        "facts": all(any(alt in text for alt in group) for group in q["facts"]),
        "forbidden": not (set(q["forbidden"]) & cited),
    }
    return all(checks.values()), checks


# Jalankan semua soal x jumlah run x tiap model, catat log, kembalikan tabel hasil.
def run(models, runs, as_of, questions_path="data/questions.json", out_dir="results"):
    cfg = llm.load_config()
    qs = json.load(open(questions_path, encoding="utf-8"))
    rows, log = [], open(f"{out_dir}/runs.jsonl", "a", encoding="utf-8")
    for name in models:
        m = llm.get_model(cfg, name)
        accs, tin, tout = [], 0, 0
        for r in range(1, runs + 1):
            correct = 0
            for q in qs:
                res = ask(q["question"], m, cfg, as_of=as_of)
                ok, checks = grade(q, res)
                correct += ok
                tin += res["tokens_in"]; tout += res["tokens_out"]
                log.write(json.dumps({"ts": datetime.now().isoformat(timespec="seconds"), "model": name, "model_id": m["model"],
                                      "run": r, "n": q["n"], "ok": ok, "checks": checks, "res": res}, ensure_ascii=False) + "\n")
            accs.append(correct / len(qs))
            print(f"{name} run {r}: {correct}/{len(qs)}", flush=True)
        n = runs * len(qs)
        pi, po = tin / n, tout / n
        usd = lambda a, b: (pi * a + po * b) / 1e6 * 1000
        rows.append({"model": f'{name} ({m["model"]})', "accs": accs,
                     "paid_idr": usd(m["price_in_per_m"], m["price_out_per_m"]) * cfg["idr_per_usd"],
                     "list_idr": usd(m["list_price_in_per_m"], m["list_price_out_per_m"]) * cfg["idr_per_usd"],
                     "tok_in": pi, "tok_out": po})
    return render(rows, cfg["idr_per_usd"], as_of)


# Susun tabel markdown: akurasi per run dan biaya per 1.000 soal.
def render(rows, kurs, as_of):
    t = ["| Model | Run 1 | Run 2 | Run 3 | Biaya/1.000 soal (dibayar) | Biaya/1.000 soal (jika harga list) | Token rata2 in/out |", "|---|---|---|---|---|---|---|"]
    for r in rows:
        a = [f"{x:.0%}" for x in r["accs"]] + ["-"] * (3 - len(r["accs"]))
        t.append(f'| {r["model"]} | {a[0]} | {a[1]} | {a[2]} | Rp{r["paid_idr"]:,.0f} | Rp{r["list_idr"]:,.0f} | {r["tok_in"]:.0f}/{r["tok_out"]:.0f} |')
    t.append(f"\nas-of {as_of}, kurs Rp{kurs:,}/USD. Akurasi = soal benar / 21 (verdict + sumber + fakta kunci, lihat brain/evalrun.py).")
    return "\n".join(t)
