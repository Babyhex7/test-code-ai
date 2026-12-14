"""FILE: brain/tools.py - ALAT QUERY DATA BERSIH.
Fungsi-fungsi yang dipanggil model lewat tool calling. Semua pencarian dan hitungan dilakukan DI SINI,
bukan oleh model, jadi hasilnya pasti dan sama tiap run.
- find_student   : cari murid by nama/nomor. Hasil: found / ambiguous (nama kembar) / not_found (+ nama mirip)
- list_students  : daftar + jumlah murid dengan filter guru/status/sisa sesi
- find_payments  : cari pembayaran + tebakan murid beserta alasan (pengirim sering orang tua)
- TOOL_SPECS     : deskripsi tool yang dikirim ke model
Nomor HP selalu di-mask sebelum keluar dari file ini (aturan K19).
"""
import difflib
import re

from .clean import load_payments, load_students, mask_phone, normalize_phone


class Data:
    # Muat data murid dan pembayaran yang sudah bersih.
    def __init__(self, students=None, payments=None):
        self.students = students if students is not None else load_students()
        self.payments = payments if payments is not None else load_payments()

    # Bentuk ringkas satu murid untuk model; nomor HP di-mask.
    @staticmethod
    def view(s):
        """Bentuk aman untuk model/log: nomor di-mask (K19)."""
        v = {k: s[k] for k in ("id", "name", "teacher", "status", "sessions_left", "join", "flags")}
        v["phone"] = mask_phone(s["phone"])
        return v

    # Cari murid by nama atau nomor: found / ambiguous / not_found (+ nama mirip).
    def find_student(self, query):
        q = query.strip()
        digits = re.sub(r"\D", "", q)
        if len(digits) >= 9:
            p, _ = normalize_phone(q)
            hits = [s for s in self.students if s["phone"] == p]
            if not hits:
                return {"result": "not_found", "query_type": "phone", "candidates": []}
            return {"result": "found", "query_type": "phone", "candidates": [self.view(s) for s in hits]}
        qt = re.findall(r"\w+", q.lower())
        hits = [s for s in self.students if qt and set(qt) <= set(re.findall(r"\w+", s["name"].lower()))]
        if len(hits) == 1:
            return {"result": "found", "query_type": "name", "candidates": [self.view(hits[0])]}
        if len(hits) > 1:
            return {"result": "ambiguous", "query_type": "name", "candidates": [self.view(s) for s in hits]}
        names = [s["name"] for s in self.students]
        close = difflib.get_close_matches(q, names, n=3, cutoff=0.6)
        sug = [self.view(s) for s in self.students if s["name"] in close]
        return {"result": "not_found", "query_type": "name", "candidates": [], "similar_names": sug}

    # Daftar dan jumlah murid sesuai filter guru/status/sisa sesi.
    def list_students(self, teacher=None, status=None, sessions_left=None):
        rows = [s for s in self.students
                if (teacher is None or s["teacher"] == teacher)
                and (status is None or s["status"] == status)
                and (sessions_left is None or s["sessions_left"] == sessions_left)]
        return {"count": len(rows), "students": [self.view(s) for s in rows],
                "filter": {"teacher": teacher, "status": status, "sessions_left": sessions_left}}

    # Tebak pembayaran milik murid mana, lengkap dengan skor dan alasan.
    def match_payment(self, p):
        text = set(re.findall(r"\w+", (p["note"] + " " + p["sender"]).lower()))
        sender = re.findall(r"\w+", p["sender"].lower())
        cands = []
        for s in self.students:
            toks = re.findall(r"\w+", s["name"].lower())
            score, why = 0, []
            if len(toks) > 1 and set(toks) <= text:
                score += 3; why.append("nama lengkap murid ada di sender/berita")
            elif toks[0] in text:
                score += 1; why.append(f"nama depan '{toks[0]}' ada di sender/berita")
            if len(toks) > 1 and score:
                if toks[-1] in sender:
                    score += 1; why.append("nama belakang murid = nama pengirim (kemungkinan orang tua)")
                elif any(len(t) == 1 and t == toks[-1][0] for t in sender):
                    score += 1; why.append("inisial belakang pengirim cocok")
            if score:
                cands.append({"student": self.view(s), "score": score, "why": why})
        cands.sort(key=lambda c: -c["score"])
        if not cands:
            status = "no_match"
        elif len(cands) > 1:
            status = "ambiguous"
        else:
            status = "strong" if cands[0]["score"] >= 3 else "likely" if cands[0]["score"] == 2 else "weak"
        return {"payment": p, "match_status": status, "candidates": cands}

    # Cari pembayaran (by kata kunci) beserta kandidat muridnya.
    def find_payments(self, query=None):
        q = (query or "").lower().split()
        ps = [p for p in self.payments
              if not q or all(t in (p["note"] + " " + p["sender"]).lower() for t in q)]
        return {"count": len(ps), "payments": [self.match_payment(p) for p in ps]}


TOOL_SPECS = [
    {"name": "find_student", "description": "Cari murid berdasar nama atau nomor WA. Bisa mengembalikan found, ambiguous (banyak kandidat), atau not_found (+ nama mirip).",
     "parameters": {"type": "object", "properties": {"query": {"type": "string"}}, "required": ["query"]}},
    {"name": "list_students", "description": "Daftar dan jumlah murid dengan filter. teacher: Kak Rina|Kak Yosua|Kak Mega. status: aktif|cuti|nonaktif. sessions_left: angka.",
     "parameters": {"type": "object", "properties": {"teacher": {"type": ["string", "null"]}, "status": {"type": ["string", "null"]}, "sessions_left": {"type": ["integer", "null"]}}}},
    {"name": "find_payments", "description": "Cari pembayaran (semua jika query kosong) beserta kandidat murid dan alasannya. query = kata di berita/pengirim, mis. nama.",
     "parameters": {"type": "object", "properties": {"query": {"type": ["string", "null"]}}}},
]


# Jalankan tool yang diminta model dengan argumennya.
def call_tool(data, name, args):
    if name not in ("find_student", "list_students", "find_payments"):
        return {"error": f"tool tidak dikenal: {name}"}
    return getattr(data, name)(**args)
