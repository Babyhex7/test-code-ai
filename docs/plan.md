# Plan: Company Brain Mini (Musti Musik take-home)

Status: dipakai untuk submit. Semua data fiktif. Kunci jawaban ditulis dengan bantuan AI lalu direvisi setelah eval pertama (lihat bagian E di test-cases.md).

## 1. Keputusan (hasil Grill Me)

| Topik | Keputusan |
|---|---|
| Bahasa | Python (stdlib sebisa mungkin) |
| Provider model | Gratis. Satu klien OpenAI-compatible, jadi bisa OpenRouter (`:free`), Gemini free tier, Groq free, atau Ollama lokal. Ganti model = ganti 1 baris di `config/models.json` |
| Dua model | 1 murah/kecil + 1 lebih kuat. ID model diisi saat API key tersedia (ID model gratis sering berubah, jangan ditebak) |
| Golden answer | Draft dari AI, direvisi setelah eval pertama: `docs/test-cases.md` |
| Interface | CLI + web UI kecil (tanya jawab, daftar usulan, tombol approve/reject) |
| Ukuran akurasi | Otomatis, tanpa LLM judge (gratis, deterministik): cek tipe jawaban + sumber + fakta kunci |

## 2. Arsitektur

```
data/            sumber kebenaran mentah (tidak diedit manual oleh kode)
  rules.json     20 aturan K01-K20 + status (active/on_hold) + riwayat versi
  students.csv   data murid MENTAH (berantakan, sengaja)
  payments.csv   pembayaran MENTAH
  chat_2026-12-12.txt
  questions.json 21 pertanyaan + golden answer
config/models.json   daftar model (provider, base_url, model id, harga per 1M token)
brain/
  clean.py       normalisasi + deteksi anomali (deterministik)
  tools.py       fungsi query data bersih (dipanggil model via tool calling)
  llm.py         klien OpenAI-compatible tipis (+ hitung token)
  ask.py         loop tanya jawab: aturan + tools -> jawaban JSON
  update.py      chat -> usulan (proposal) -> approve/reject -> tulis rules.json
  evalrun.py     jalankan 21 soal x 3 run x N model -> tabel hasil
web/app.py       web UI kecil
tests/           unit test cleaning + tools + update flow (tanpa LLM)
```

### Kenapa bukan "kirim seluruh tabel ke model"
- Hitungan (murid aktif Kak Rina, aktif tapi sisa 0) dihitung kode, bukan ditebak model. Hasil selalu sama.
- Ambiguitas (dua Budi Santoso, dua Cherry, pembayaran atas nama orang tua) dideteksi kode dan dikembalikan sebagai kandidat. Model tidak bisa memilih diam-diam.
- Data bersih lebih kecil, jadi lebih murah dan model kecil pun cukup.
- Nomor HP di-mask sebelum masuk model/log (K19).
- Aturan (20 baris, pendek) dimuat dari `rules.json` ke konteks. Tidak ditanam di kode prompt: update aturan = update data.

## 3. Cleaning data (deterministik)

Murid:
- No WA: ambil digit, `0...` atau `+62`/`62-` jadi `62...`. Nomor yang panjangnya beda dari mayoritas (13 digit) ditandai `phone_length_unusual` (M07, 12 digit), hanya peringatan.
- Guru: alias map (`Rina`, `Kak Rina`, `rina s`, `Rina S.`, `kak rina` -> Kak Rina / Rina Susanti; `Yosua`/`Kak Yosua`; `Mega`/`Kak Mega`/`kak mega`). Tidak dikenal -> `unknown_teacher`, tidak ditebak.
- Status: lowercase; nilai yang dikenal `aktif`, `cuti`, `berhenti`, `stop`. `berhenti` dan `stop` dipetakan ke `nonaktif` (nilai asli disimpan).
- Tanggal ke ISO (kolom sisa dan join disimpan terpisah, lihat risiko R1). Format `dd/mm/yyyy` dan `dd-mm-yyyy` dianggap hari-bulan-tahun.
- Nama: pencocokan exact (case-insensitive) lalu awalan kata. Hasil >1 baris = `ambiguous`, kembalikan semua kandidat. Tidak ada hasil = `not_found` plus saran terdekat (fuzzy), tidak diasumsikan sama.
- Anomali dicatat: nama 1 kata (M08, melanggar K02), nama kembar (Budi Santoso M03/M17, Cherry M08/M21).

Pembayaran:
- Pengirim sering orang tua. Pencocokan memakai sinyal: nama murid di berita transfer, nama pengirim vs nama murid/nama belakang, nominal, tanggal vs tanggal join. Hasilnya skor + alasan, bukan keputusan.
- Jika lebih dari satu kandidat murid masuk akal, hasil = `ambiguous` dengan semua kandidat.

## 4. Alur update dari chat

1. `ingest-chat data/chat_2026-12-12.txt`
2. Model mengekstrak kandidat perubahan (JSON ketat): target aturan, aksi (`edit`/`hold`/`add`), teks baru, `effective_from`, kutipan bukti, pembicara.
3. Yang bukan keputusan masuk daftar `ignored` beserta alasan (pertanyaan, obrolan, "nanti dibahas").
4. Hasil disimpan sebagai `pending`. `rules.json` TIDAK berubah.
5. Manusia `approve <id>` atau `reject <id>`. Hanya approve yang menulis ke `rules.json`, dengan versi lama disimpan (bisa dilihat dan dikembalikan).
6. Jawaban sadar tanggal (`--as-of`): perubahan `effective_from` 15 Des hanya berlaku mulai tanggal itu.

Ekspektasi dari chat 12 Des (detail di test-cases):
- Usulan 1: K09 ditahan (on_hold), K08 berlaku. Sumber: Head Sales 09.52.
- Usulan 2: K06 durasi 20 -> 25 menit, mulai 2026-12-15. Sumber: Head Sales 10.10.
- Diabaikan: link meet, ucapan terima kasih, charger, pertanyaan Admin B soal budget (konteks saja), usulan "trial Minggu ditiadakan" (bukan keputusan, dibahas di weekly), "siap kak".

## 5. Pengukuran

- Per soal: `verdict` (answer / unknown / conflict / ambiguous), `sources` wajib, dan `facts` (kata kunci wajib). Benar = ketiganya terpenuhi.
- 21 soal x 3 run x 2 model. Suhu 0.2 agar run bisa berbeda.
- Biaya per 1.000 soal = rata-rata token input/output per soal x harga per 1M token (dari config) x 1000. Model gratis dilaporkan Rp0 plus "biaya jika bayar" dari harga list. Kurs di config.
- Output: `results/results.md` (satu tabel: model, akurasi run 1/2/3, biaya) + `results/runs.jsonl` (jawaban mentah).

## 6. Risiko dan hal yang perlu dikonfirmasi Bagas

- R1. Di teks tugas, kolom `SISA SESI` dan `JOIN` tempelannya menempel. Saya pisahkan manual: sisa = digit awal, join = sisanya. Kasus M02 (`203/09/2026`): dibaca sisa 2 + join `03/09/2026` (tanggal lain selalu 2 digit hari). Kalau tabel asli menunjukkan sisa 20, golden answer soal aktif-sisa-0 tidak berubah, tapi cek di tabel asli.
- R2. "Aktif" tidak termasuk `cuti`. Asumsi ini mempengaruhi soal murid aktif Kak Rina (M15 cuti tidak dihitung).
- R3. K05 vs K06 dan K08 vs K09 dianggap konflik yang harus disebut, walau K06 eksplisit mengganti K05. Jawaban menyebut keduanya.
- R4. Soal "free trial lagi" dan "harga paket private 8 sesi" tidak punya aturan: jawaban benar = tidak tahu.
- R5. Tidak ada API key, jadi run model belum bisa dilakukan sebelum Bagas menyediakan key (atau Ollama).
- R6. Project tidak punya `bruno/`. Web UI punya endpoint HTTP, tapi tidak ada koleksi Bruno untuk diupdate.

## 7. Urutan kerja (budget 4 jam)

1. Docs: plan + test-cases (selesai draft)
2. Data mentah + `clean.py` + `tools.py` + unit test (tanpa LLM)
3. `ask.py` + `llm.py` + config 2 model
4. `evalrun.py` + tabel hasil
5. `update.py` + CLI approve/reject + before/after
6. Web UI kecil
7. README, naskah video, catatan jam kerja
