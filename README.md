# Company Brain Mini (Musti Musik take-home)

Sistem kecil yang menjawab pertanyaan tim dari 20 aturan + 2 tabel data berantakan: menyebut sumber, bilang "tidak tahu" / "konflik" / "ambigu", dan bisa diupdate dari chat lewat persetujuan manusia. Semua data fiktif. Stdlib Python saja, tanpa dependency.

Rencana dan golden answer: [docs/plan.md](docs/plan.md), [docs/test-cases.md](docs/test-cases.md).

## Peta file

| File | Fungsi |
|---|---|
| `main.py` | CLI: ask, eval, ingest-chat, proposals, approve/reject, serve |
| `brain/clean.py` | Bersihkan data berantakan (nomor, guru, status, tanggal) |
| `brain/tools.py` | Tool query data bersih untuk model (cari murid, daftar/hitung, pembayaran) |
| `brain/rules.py` | Baca/tulis aturan berversi, sadar tanggal |
| `brain/llm.py` | Klien model OpenAI-compatible (provider dari config) |
| `brain/ask.py` | Loop tanya jawab: aturan + tool -> JSON jawaban |
| `brain/update.py` | Chat -> usulan -> approve/reject |
| `brain/evalrun.py` | Penilaian otomatis + tabel akurasi/biaya |
| `web/app.py`, `web/index.html` | Web UI kecil |
| `config/models.json` | Daftar 2 model + harga (tempat ganti model) |
| `data/rules.json` | 20 aturan K01-K20 + versi dan status |
| `data/students.csv`, `data/payments.csv` | Data mentah murid dan pembayaran (fiktif, sengaja berantakan) |
| `data/chat_2026-12-12.txt` | Potongan chat untuk tes update |
| `data/questions.json` | 21 pertanyaan + golden answer untuk eval |
| `data/proposals.json` | Dibuat otomatis: usulan perubahan (pending/approved/rejected) |
| `tests/` | Unit test tanpa LLM |
| `results/` | Output eval: results.md, runs.jsonl |
| `docs/` | Plan, test case/golden answer, naskah video |

## Menjalankan

```bash
# 1. Isi config/models.json: field "model" (ID model valid di provider) untuk "murah" dan "kuat".
#    Provider apa pun yang OpenAI-compatible: OpenRouter (model ":free"), Gemini, Groq, Ollama (base_url http://localhost:11434/v1).
export OPENROUTER_API_KEY=...          # sesuai api_key_env di config

python -m unittest discover -s tests -t .   # unit test cleaning, tools, alur update, penilaian (tanpa LLM)
python main.py ask "Berapa murid aktif Kak Rina sekarang?" --model murah
python main.py eval                         # 21 soal x 3 run x 2 model -> results/results.md
python main.py ingest-chat data/chat_2026-12-12.txt   # buat USULAN, rules.json tidak berubah
python main.py proposals
python main.py approve U1 --by nama         # baru di sini rules.json berubah
python main.py serve                        # web UI http://localhost:8000
```

Ganti model = ubah satu baris `"model"` di `config/models.json`. Pengetahuan tidak ada di prompt: aturan dimuat dari `data/rules.json`, data murid dari CSV.

## Kenapa tidak menyerahkan seluruh tabel ke model

| Masalah di data | Ditangani di kode (`brain/clean.py`, `brain/tools.py`) |
|---|---|
| Format nomor beda-beda | Normalisasi ke `62...`, pencarian nomor cocok walau format beda |
| Nama guru ditulis macam-macam (`rina s`, `Rina S.`, `kak rina`) | Alias ke nama kanonik; yang tidak dikenal = `unknown_teacher`, tidak ditebak |
| Status `AKTIF`/`Aktif`, `stop`/`berhenti` | Dinormalkan; `cuti` tidak dihitung aktif |
| Nama kembar (Budi Santoso, Cherry) | Tool mengembalikan `ambiguous` + semua kandidat, model tidak bisa memilih diam-diam |
| Pembayaran atas nama orang tua | Skor kandidat + alasan (nama belakang, inisial, nama di berita); >1 kandidat = `ambiguous` |
| Hitungan ("berapa", "yang mana saja") | Dihitung kode, bukan model: hasil sama setiap run |
| Nomor HP (K19) | Di-mask sebelum masuk model dan log |

Akibatnya model kecil pun cukup, input token jauh lebih kecil, dan kesalahan hitung/pilih-diam-diam tidak mungkin terjadi.

## Update dari chat (human in the loop)

`ingest-chat` -> model mengusulkan JSON -> validator menolak usulan yang menunjuk aturan tak ada atau mengutip bukti yang tidak ada di chat -> disimpan `pending` -> `approve`/`reject`. `rules.json` hanya ditulis oleh `approve`, versi lama tetap tersimpan, `effective_from` dihormati (`--as-of`). Pembahasan yang bukan keputusan (pertanyaan, "nanti dibahas di weekly") masuk daftar diabaikan beserta alasan.

## Hasil

21 pertanyaan x 3 run x 2 model, lewat OpenRouter, tanggal acuan 2026-12-14. Dijalankan dengan `python main.py eval`.

| Model | Run 1 | Run 2 | Run 3 | Biaya per 1.000 pertanyaan |
|---|---|---|---|---|
| murah: openai/gpt-oss-20b | 71% (15/21) | 81% (17/21) | 81% (17/21) | Rp1.714 |
| kuat: anthropic/claude-haiku-5.5 | 100% (21/21) | 95% (20/21) | 90% (19/21) | Rp8.942 |

Kurs Rp16.500 per USD; biaya dihitung dari rata-rata token (murah 2.056 masuk / 325 keluar, kuat 3.871 / 310) x harga per 1 juta token di `config/models.json`. Total biaya seluruh eval sekitar Rp700.

Detail per soal (Benar/Salah per run beserta alasannya): [results/results.md](results/results.md). Isi persis tiap jawaban model: [results/jawaban-lengkap.md](results/jawaban-lengkap.md). Catatan mentah: `results/runs.jsonl`.

Yang terbaca dari hasil:
- Model murah paling sering salah di soal berbasis data murid dan pembayaran (soal 15, 18, 19, 20) dan jawabannya berubah-ubah antar run (71% sampai 81%). Model kuat lebih stabil.
- Kesalahan umum model kuat adalah label jenis jawaban, mis. soal 9 (tidak ada aturan, tetapi diberi label `conflict`).
- Beberapa "Salah" adalah jawaban yang isinya benar tapi tidak mengandung kata kunci (soal 2, "dua kata"). Penilaiannya berbasis kata, bukan makna.
- Kunci soal 19 dan 21 direvisi setelah eval pertama, alasannya di `docs/test-cases.md` bagian E. Angka di atas dari eval ulang penuh dengan kunci revisi.

## Batasan yang diketahui

- Kolom sisa sesi dan join pada tempelan tugas menempel (mis. `203/09/2026`); dipisah manual: M02 sisa 2, join 03/09/2026. Cek ke tabel asli.
- Penilaian otomatis memakai verdict + sumber + kata kunci; jawaban benar yang diparafrasekan ekstrem bisa dinilai salah.
- Golden answer ditulis AI sebagai draft, wajib direview manusia sebelum angka akurasi dipercaya.
