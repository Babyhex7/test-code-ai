"""FILE: tests/test_clean_tools.py - UNIT TEST pembersih data dan tool query (tanpa LLM).
Mengecek normalisasi nomor/guru/status/tanggal, nama kembar -> ambiguous, nama tidak ada -> not_found,
hitungan murid aktif Kak Rina = 6, aktif sisa 0 = 4 murid, dan pencocokan pembayaran.
"""
import unittest

from brain.clean import mask_phone, normalize_date, normalize_phone, normalize_status, normalize_teacher
from brain.tools import Data


class T(unittest.TestCase):
    def setUp(self):
        self.d = Data()

    def test_phone(self):
        self.assertEqual(normalize_phone("+62 812-0000-0102")[0], "6281200000102")
        self.assertEqual(normalize_phone("0812 0000 0104")[0], "6281200000104")
        self.assertEqual(normalize_phone("62-812-0000-0109")[0], "6281200000109")
        self.assertTrue(normalize_phone("08120000107")[1])
        self.assertEqual(mask_phone("6281200000109"), "62812****0109")

    def test_teacher_status_date(self):
        for r in ["rina s", "Rina S.", "kak rina", "Rina"]:
            self.assertEqual(normalize_teacher(r), "Kak Rina")
        self.assertEqual(normalize_teacher("Budi"), "unknown_teacher")
        self.assertEqual(normalize_status("AKTIF"), "aktif")
        self.assertEqual(normalize_status("stop"), "nonaktif")
        self.assertEqual(normalize_date("03/09/2026"), "2026-09-03")
        self.assertEqual(normalize_date("15-11-2026"), "2026-11-15")

    def test_find(self):
        r = self.d.find_student("Budi Santoso")
        self.assertEqual((r["result"], [c["id"] for c in r["candidates"]]), ("ambiguous", ["M03", "M17"]))
        r = self.d.find_student("Cherry")
        self.assertEqual([c["id"] for c in r["candidates"]], ["M08", "M21"])
        r = self.d.find_student("Dimas Prakoso")
        self.assertEqual(r["result"], "not_found")
        self.assertEqual(r["similar_names"][0]["id"], "M05")
        r = self.d.find_student("0812-0000-0109")
        self.assertEqual([c["id"] for c in r["candidates"]], ["M09"])

    def test_lists(self):
        r = self.d.list_students(teacher="Kak Rina", status="aktif")
        self.assertEqual((r["count"], [s["id"] for s in r["students"]]), (6, ["M01", "M04", "M09", "M12", "M19", "M21"]))
        r = self.d.list_students(status="aktif", sessions_left=0)
        self.assertEqual([s["id"] for s in r["students"]], ["M04", "M10", "M14", "M19"])

    def test_payments(self):
        by = {x["payment"]["id"]: x for x in self.d.find_payments()["payments"]}
        self.assertEqual(by["P1"]["match_status"], "ambiguous")
        self.assertEqual({c["student"]["id"] for c in by["P1"]["candidates"]}, {"M08", "M21"})
        self.assertEqual(by["P4"]["match_status"], "strong")
        self.assertEqual(by["P5"]["match_status"], "strong")
        self.assertEqual(by["P2"]["candidates"][0]["student"]["id"], "M18")


if __name__ == "__main__":
    unittest.main()
