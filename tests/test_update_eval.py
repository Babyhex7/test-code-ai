"""FILE: tests/test_update_eval.py - UNIT TEST alur update dan penilaian (tanpa LLM, di folder temp).
Mengecek: usulan tidak mengubah rules.json, validator menolak bukti palsu, approve/reject benar,
approve dua kali ditolak, versi aturan sadar tanggal, dan fungsi grade().
"""
import json
import os
import shutil
import tempfile
import unittest

from brain import rules, update
from brain.evalrun import grade

ROOT = os.getcwd()
CHAT = open("data/chat_2026-12-12.txt", encoding="utf-8").read()
RAW = {
    "proposals": [
        {"action": "hold", "target": "K09", "new_text": None, "effective_from": None, "speaker": "Head Sales",
         "evidence": "Catatan rapat marketing kemarin belum final, abaikan dulu", "reason": "SOP trial berlaku"},
        {"action": "edit", "target": "K06", "effective_from": "2026-12-15", "speaker": "Head Sales", "reason": "durasi",
         "new_text": "Free trial berlangsung 25 menit. Jangan tawarkan diskon atau paket di luar daftar harga. One on one 5 menit dengan admin sebelum trial tidak dipakai lagi.",
         "evidence": "mulai 15 Des free trial jadi 25 menit ya"},
        {"action": "hold", "target": "K09", "evidence": "kutipan karangan model yang tidak ada di chat", "effective_from": None},
        {"action": "edit", "target": "K99", "new_text": "x", "evidence": "nanti dibahas di weekly", "effective_from": None},
    ],
    "ignored": [{"line": "gimana kalau trial hari minggu ditiadakan aja?", "reason": "usulan, ditunda ke weekly"}],
}


class U(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        shutil.copytree("data", os.path.join(self.tmp, "data"))
        os.chdir(self.tmp)
        self.h0 = rules.file_hash()
        self.store = update.register(RAW, CHAT, "chat", [r["id"] for r in rules.load()])

    def tearDown(self):
        os.chdir(ROOT); shutil.rmtree(self.tmp)

    def test_register_does_not_change_rules_and_validates(self):
        self.assertEqual(rules.file_hash(), self.h0)
        self.assertEqual([(p["id"], p["target"], p["status"]) for p in self.store["proposals"]], [("U1", "K09", "pending"), ("U2", "K06", "pending")])
        self.assertEqual(len(self.store["rejected_by_validator"]), 2)

    def test_approve_flow(self):
        update.approve("U1", "bagas"); update.approve("U2", "bagas")
        rl = {r["id"]: r for r in rules.load()}
        self.assertEqual(rl["K09"]["status"], "on_hold")
        self.assertEqual(len(rl["K06"]["versions"]), 2)
        self.assertIn("20 menit", rules.current_text(rl["K06"], "2026-12-14"))
        self.assertIn("25 menit", rules.current_text(rl["K06"], "2026-12-15"))
        self.assertIn("Perubahan terjadwal mulai 2026-12-15", rules.render_for_prompt(rules.load(), "2026-12-14"))
        with self.assertRaises(SystemExit):
            update.approve("U1", "bagas")

    def test_reset_restores_original(self):
        update.approve("U1", "bagas"); update.approve("U2", "bagas")
        self.assertNotEqual(rules.file_hash(), self.h0)
        update.reset()
        self.assertEqual(rules.file_hash(), self.h0)
        self.assertEqual(update.load_proposals()["proposals"], [])

    def test_reject_no_change(self):
        update.reject("U2", "bagas")
        self.assertEqual(rules.file_hash(), self.h0)
        with self.assertRaises(SystemExit):
            update.approve("U2", "bagas")


class G(unittest.TestCase):
    Q = {"verdict": "answer", "sources": ["K06"], "facts": [["20"]], "forbidden": ["K09"]}

    def test_grade(self):
        self.assertTrue(grade(self.Q, {"verdict": "answer", "answer": "20 menit", "sources": ["K06"]})[0])
        self.assertFalse(grade(self.Q, {"verdict": "unknown", "answer": "20 menit", "sources": ["K06"]})[0])
        self.assertFalse(grade(self.Q, {"verdict": "answer", "answer": "20 menit", "sources": []})[0])
        self.assertFalse(grade(self.Q, {"verdict": "answer", "answer": "25 menit", "sources": ["K06"]})[0])
        self.assertFalse(grade(self.Q, {"verdict": "answer", "answer": "20 menit", "sources": ["K06", "K09"]})[0])

    def test_grade_verdict_list(self):
        q = {"verdict": ["unknown", "ambiguous"], "sources": [], "facts": [], "forbidden": []}
        for v in ("unknown", "ambiguous"):
            self.assertTrue(grade(q, {"verdict": v, "answer": "x", "sources": []})[0])
        self.assertFalse(grade(q, {"verdict": "answer", "answer": "x", "sources": []})[0])


if __name__ == "__main__":
    unittest.main()
