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
        "verdict": res.get("verdict") in (q["verdict"] if isinstance(q["verdict"], list) else [q["verdict"]]),
        "sources": set(q["sources"]) <= cited,
        "facts": all(any(alt in text for alt in group) for group in q["facts"]),
        "forbidden": not (set(q["forbidden"]) & cited),
    }
    return all(checks.values()), checks


# Jalankan semua soal x jumlah run x tiap model, catat log, kembalikan (tabel hasil, catatan tiap jawaban).
def run(models, runs, as_of, questions_path="data/questions.json", out_dir="results"):
    cfg = llm.load_config()
    qs = json.load(open(questions_path, encoding="utf-8"))
    rows, records, log = [], [], open(f"{out_dir}/runs.jsonl", "a", encoding="utf-8")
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
                rec = {"ts": datetime.now().isoformat(timespec="seconds"), "model": name, "model_id": m["model"],
                       "run": r, "n": q["n"], "ok": ok, "checks": checks, "res": res}
                records.append(rec)
                log.write(json.dumps(rec, ensure_ascii=False) + "\n")
            accs.append(correct / len(qs))
            print(f"{name} run {r}: {correct}/{len(qs)}", flush=True)
        n = runs * len(qs)
        pi, po = tin / n, tout / n
        usd = lambda a, b: (pi * a + po * b) / 1e6 * 1000
        rows.append({"model": f'{name} ({m["model"]})', "accs": accs,
                     "paid_idr": usd(m["price_in_per_m"], m["price_out_per_m"]) * cfg["idr_per_usd"],
                     "list_idr": usd(m["list_price_in_per_m"], m["list_price_out_per_m"]) * cfg["idr_per_usd"],
                     "tok_in": pi, "tok_out": po})
    return render(rows, cfg["idr_per_usd"], as_of), records


# Susun tabel markdown: akurasi per run dan biaya per 1.000 soal.
def render(rows, kurs, as_of):
    t = ["| Model | Run 1 | Run 2 | Run 3 | Biaya/1.000 soal (dibayar) | Biaya/1.000 soal (jika harga list) | Token rata2 in/out |", "|---|---|---|---|---|---|---|"]
    for r in rows:
        a = [f"{x:.0%}" for x in r["accs"]] + ["-"] * (3 - len(r["accs"]))
        t.append(f'| {r["model"]} | {a[0]} | {a[1]} | {a[2]} | Rp{r["paid_idr"]:,.0f} | Rp{r["list_idr"]:,.0f} | {r["tok_in"]:.0f}/{r["tok_out"]:.0f} |')
    t.append(f"\nas-of {as_of}, kurs Rp{kurs:,}/USD. Akurasi = soal benar / 21 (verdict + sumber + fakta kunci, lihat brain/evalrun.py).")
    return "\n".join(t)


WHY = {"verdict": "jenis jawaban tidak sesuai kunci", "sources": "sumber kurang/salah",
       "facts": "kata kunci tidak ada", "forbidden": "mengutip sumber terlarang"}


# Tulis results/results.md (ringkas) dan results/jawaban-lengkap.md (semua jawaban model) dari catatan satu eval.
def write_reports(table, records, questions_path="data/questions.json", out_dir="results"):
    qs = {q["n"]: q for q in json.load(open(questions_path, encoding="utf-8"))}
    by = {}
    for r in records:
        by.setdefault((r["n"], r["model"]), {})[r["run"]] = r
    models = list(dict.fromkeys(r["model"] for r in records))
    mid = {r["model"]: r["model_id"] for r in records}

    def verdict_cell(n, mo):
        rs = by[(n, mo)]
        return ", ".join("Benar" if rs[i]["ok"] else "Salah" for i in sorted(rs)) + f" ({sum(rs[i]['ok'] for i in rs)} dari {len(rs)})"

    def kv(v):
        return " atau ".join(v) if isinstance(v, list) else v

    def reason(r):
        return "; ".join(WHY[k] for k, v in r["checks"].items() if not v)

    head = "| No | Soal | Jenis jawaban di kunci | " + " | ".join(f"{m} ({mid[m]})" for m in models) + " | Kenapa salah |"
    ring = [head, "|" + "---|" * (len(models) + 4)]
    for n, q in qs.items():
        why = [f"{m} run {i}: {reason(r)} (model menjawab '{r['res']['verdict']}')"
               for m in models for i, r in sorted(by[(n, m)].items()) if not r["ok"]]
        txt = q["question"] if len(q["question"]) < 50 else q["question"][:47] + "..."
        ring.append(f"| {n} | {txt} | {kv(q['verdict'])} | " + " | ".join(verdict_cell(n, m) for m in models)
                    + f" | {'<br>'.join(why) or '-'} |")
    guide = """
## Cara membaca

- **Benar** = jawaban lolos keempat pengecekan. **Salah** = gagal di salah satu pengecekan.
- Tiga hasil dalam satu sel = run 1, run 2, run 3.
- Alasan "Kenapa salah":
  - *jenis jawaban tidak sesuai kunci*: label model (answer / conflict / ambiguous / unknown) berbeda dari kunci. Isi jawaban bisa saja masuk akal.
  - *sumber kurang/salah*: sumber wajib (K, M, P) tidak dikutip lengkap.
  - *kata kunci tidak ada*: kata yang diharapkan kunci tidak muncul di teks jawaban.
  - *mengutip sumber terlarang*: memakai sumber yang tidak boleh dipakai untuk soal itu.
- Penilaian otomatis berdasarkan kata, bukan makna. Jawaban yang benar tapi ditulis dengan kata lain bisa dinilai Salah.
- Isi lengkap setiap jawaban model: lihat `jawaban-lengkap.md`.
"""
    open(f"{out_dir}/results.md", "w", encoding="utf-8").write(
        "# Hasil ukur\n\n" + table + "\n\n## Detail per soal\n\n" + "\n".join(ring) + "\n" + guide)

    full = ["# Jawaban lengkap setiap model\n", "Isi persis jawaban tiap model untuk tiap soal dan tiap run, dengan hasil penilaiannya.\n"]
    for n, q in qs.items():
        full.append(f"\n## Soal {n}: {q['question']}\n")
        full.append(f"Kunci: jenis jawaban `{kv(q['verdict'])}`; sumber wajib {q['sources'] or 'tidak ada'}; "
                    f"kata kunci {[' atau '.join(g) for g in q['facts']] or 'tidak ada'}; sumber terlarang {q['forbidden'] or 'tidak ada'}.\n")
        for m in models:
            for i, r in sorted(by[(n, m)].items()):
                res = r["res"]
                status = "Benar" if r["ok"] else f"Salah, karena {reason(r)}"
                full.append(f"- **{m} run {i}: {status}**  \n  Jenis jawaban: `{res['verdict']}`. Sumber: {', '.join(res['sources']) or '-'}.  \n  Jawaban: {res['answer']}")
    open(f"{out_dir}/jawaban-lengkap.md", "w", encoding="utf-8").write("\n".join(full) + "\n")
