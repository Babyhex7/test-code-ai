"""FILE: brain/clean.py - PEMBERSIH DATA (tanpa LLM).
Mengubah data murid/pembayaran yang berantakan jadi rapi dan konsisten:
- normalize_phone  : nomor WA berbagai format -> 62xxxxxxxxxxx (+ mask_phone untuk log, aturan K19)
- normalize_teacher: 'rina s', 'Rina S.', 'kak rina' -> 'Kak Rina' (tidak dikenal = unknown_teacher, tidak ditebak)
- normalize_status : AKTIF/Aktif -> aktif; stop/berhenti -> nonaktif
- normalize_date / normalize_rupiah: tanggal ke ISO, '1.200.000' -> 1200000
- load_students / load_payments: baca CSV di data/ lalu bersihkan
Dipakai oleh: brain/tools.py.
"""
import csv
import re
from datetime import date

TEACHERS = {"rina": "Kak Rina", "yosua": "Kak Yosua", "mega": "Kak Mega"}
STATUS = {"aktif": "aktif", "cuti": "cuti", "berhenti": "nonaktif", "stop": "nonaktif"}


# Samakan format nomor WA jadi 62xxxx; tandai kalau panjangnya tidak biasa.
def normalize_phone(raw):
    """Return (angka berawalan 62, unusual). Unusual = panjang beda dari mayoritas data (13 digit); hanya peringatan."""
    d = re.sub(r"\D", "", raw or "")
    if d.startswith("0"):
        d = "62" + d[1:]
    return d, len(d) != 13


# Sembunyikan tengah nomor (62812****0109) supaya aman di log dan prompt.
def mask_phone(p):
    return p[:5] + "****" + p[-4:] if len(p) > 9 else "****"


# Samakan penulisan nama guru jadi Kak Rina/Kak Yosua/Kak Mega; tidak dikenal = unknown_teacher.
def normalize_teacher(raw):
    """Return nama guru kanonik atau 'unknown_teacher' (tidak menebak)."""
    t = re.sub(r"[^a-z ]", "", (raw or "").lower()).split()
    if t and t[0] == "kak":
        t = t[1:]
    return TEACHERS.get(t[0], "unknown_teacher") if t else "unknown_teacher"


# Samakan status: aktif, cuti, atau nonaktif (stop/berhenti).
def normalize_status(raw):
    return STATUS.get((raw or "").strip().lower(), "unknown_status")


# Ubah berbagai format tanggal jadi yyyy-mm-dd.
def normalize_date(raw):
    """yyyy-mm-dd, dd/mm/yyyy, dd-mm-yyyy -> ISO."""
    s = (raw or "").strip()
    m = re.fullmatch(r"(\d{4})-(\d{2})-(\d{2})", s)
    if m:
        return s
    m = re.fullmatch(r"(\d{1,2})[/-](\d{1,2})[/-](\d{4})", s)
    if m:
        return date(int(m[3]), int(m[2]), int(m[1])).isoformat()
    return None


# Ubah '1.200.000' jadi angka 1200000.
def normalize_rupiah(raw):
    d = re.sub(r"\D", "", raw or "")
    return int(d) if d else None


# Baca students.csv lalu bersihkan tiap barisnya (+ flag anomali).
def load_students(path="data/students.csv"):
    out = []
    with open(path, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            phone, suspect = normalize_phone(r["NO WA"])
            flags = []
            if suspect:
                flags.append("phone_length_unusual")
            if len(r["NAMA"].split()) < 2:
                flags.append("name_single_word(K02)")
            out.append({
                "id": r["ID"], "name": r["NAMA"].strip(), "phone": phone,
                "teacher": normalize_teacher(r["GURU"]), "teacher_raw": r["GURU"],
                "status": normalize_status(r["STATUS"]), "status_raw": r["STATUS"],
                "sessions_left": int(r["SISA SESI"]), "join": normalize_date(r["JOIN"]),
                "flags": flags,
            })
    return out


# Baca payments.csv lalu bersihkan tanggal dan nominal.
def load_payments(path="data/payments.csv"):
    with open(path, encoding="utf-8") as f:
        return [{"id": r["ID"], "date": normalize_date(r["TANGGAL"]),
                 "sender": r["NAMA PENGIRIM"].strip(), "amount": normalize_rupiah(r["NOMINAL"]),
                 "note": r["BERITA TRANSFER"].strip()} for r in csv.DictReader(f)]
