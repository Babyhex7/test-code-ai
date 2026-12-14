"""FILE: main.py - PINTU MASUK CLI.
Perintah: ask (tanya), eval (ukur 2 model x 3 run), ingest-chat (chat -> usulan), proposals (lihat usulan),
approve/reject (keputusan manusia), reset (kembalikan demo ke awal), serve (web UI). Contoh: python main.py ask "Free trial berapa menit?" --model murah
"""
import argparse
import json
import sys
from datetime import date

from brain import ask as askmod, evalrun, llm, update


# Baca perintah CLI lalu panggil fungsi yang sesuai.
def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("ask"); a.add_argument("question"); a.add_argument("--model", default="murah"); a.add_argument("--as-of")
    e = sub.add_parser("eval"); e.add_argument("--models", nargs="+", default=["murah", "kuat"]); e.add_argument("--runs", type=int, default=3); e.add_argument("--as-of")
    i = sub.add_parser("ingest-chat"); i.add_argument("file"); i.add_argument("--model", default="kuat")
    sub.add_parser("proposals")
    for n in ("approve", "reject"):
        p = sub.add_parser(n); p.add_argument("id"); p.add_argument("--by", default="manusia")
    sub.add_parser("reset")
    sub.add_parser("serve")
    x = ap.parse_args()
    cfg = llm.load_config() if x.cmd in ("ask", "ingest-chat") else None
    if x.cmd == "ask":
        print(json.dumps(askmod.ask(x.question, llm.get_model(cfg, x.model), cfg, x.as_of), ensure_ascii=False, indent=1))
    elif x.cmd == "eval":
        table, records = evalrun.run(x.models, x.runs, x.as_of or date.today().isoformat())
        evalrun.write_reports(table, records); print(table)
    elif x.cmd == "ingest-chat":
        show(update.ingest(x.file, llm.get_model(cfg, x.model), cfg))
    elif x.cmd == "proposals":
        show(update.load_proposals())
    elif x.cmd in ("approve", "reject"):
        print(json.dumps(getattr(update, x.cmd)(x.id, x.by), ensure_ascii=False, indent=1))
    elif x.cmd == "reset":
        update.reset(); print("Reset selesai: usulan dihapus, aturan kembali ke versi awal.")
    elif x.cmd == "serve":
        from web.app import serve
        serve()


# Cetak usulan, yang diabaikan, dan yang ditolak validator dengan rapi.
def show(s):
    for p in s["proposals"]:
        print(f'[{p["id"]}] {p["status"].upper()} {p["action"]} {p["target"]} (mulai {p.get("effective_from")})\n   bukti: "{p["evidence"]}" - {p.get("speaker")}\n   alasan: {p.get("reason")}')
        if p["action"] == "edit":
            print(f'   teks baru: {p["new_text"]}')
    for g in s["ignored"]:
        print(f'DIABAIKAN: "{g.get("line")}" -> {g.get("reason")}')
    for b in s.get("rejected_by_validator", []):
        print(f'DITOLAK VALIDATOR: {b.get("_error")}: {b.get("evidence")}')


if __name__ == "__main__":
    main()
