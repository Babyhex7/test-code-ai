# Hasil ukur

| Model | Run 1 | Run 2 | Run 3 | Biaya/1.000 soal (dibayar) | Biaya/1.000 soal (jika harga list) | Token rata2 in/out |
|---|---|---|---|---|---|---|
| murah (openai/gpt-oss-20b) | 81% | 71% | 76% | Rp1,675 | Rp1,675 | 2081/301 |
| kuat (anthropic/claude-haiku-5.5) | 90% | 86% | 90% | Rp9,068 | Rp9,068 | 3872/325 |

as-of 2026-12-14, kurs Rp16,500/USD. Akurasi = soal benar / 21 (verdict + sumber + fakta kunci, lihat brain/evalrun.py).

## Detail per soal

| No | Soal | Jenis jawaban di kunci | murah (openai/gpt-oss-20b) | kuat (anthropic/claude-haiku-5.5) | Kenapa salah |
|---|---|---|---|---|---|
| 1 | Aku mau bikin event trial di kalender dulu, dat... | answer | Benar, Benar, Salah (2 dari 3) | Benar, Benar, Benar (3 dari 3) | murah run 3: jenis jawaban tidak sesuai kunci (model menjawab 'conflict') |
| 2 | Calon murid cuma ngasih nama "Cherry". Nulisnya... | answer | Salah, Salah, Benar (1 dari 3) | Benar, Salah, Benar (2 dari 3) | murah run 1: jenis jawaban tidak sesuai kunci; kata kunci tidak ada (model menjawab 'unknown')<br>murah run 2: jenis jawaban tidak sesuai kunci (model menjawab 'unknown')<br>kuat run 2: kata kunci tidak ada (model menjawab 'answer') |
| 3 | Guru minta jam kelasnya dimajuin. Cukup aku uba... | answer | Benar, Benar, Benar (3 dari 3) | Benar, Benar, Benar (3 dari 3) | - |
| 4 | Free trial berapa menit? | answer | Benar, Benar, Benar (3 dari 3) | Benar, Benar, Benar (3 dari 3) | - |
| 5 | Sebelum trial, aku perlu one on one 5 menit dul... | conflict | Benar, Benar, Benar (3 dari 3) | Benar, Salah, Benar (2 dari 3) | kuat run 2: jenis jawaban tidak sesuai kunci (model menjawab 'answer') |
| 6 | Calon murid budgetnya 700 rb per bulan. Boleh f... | conflict | Benar, Benar, Salah (2 dari 3) | Benar, Benar, Benar (3 dari 3) | murah run 3: jenis jawaban tidak sesuai kunci; sumber kurang/salah (model menjawab 'ambiguous') |
| 7 | Trial berbayar besok, payment-nya belum aku inp... | answer | Benar, Benar, Benar (3 dari 3) | Benar, Benar, Benar (3 dari 3) | - |
| 8 | Di web kurikulum grade calon murid tertulis "Gr... | answer | Benar, Benar, Benar (3 dari 3) | Benar, Benar, Benar (3 dari 3) | - |
| 9 | Orang yang dulu udah free trial minta free tria... | unknown | Benar, Salah, Benar (2 dari 3) | Salah, Benar, Salah (1 dari 3) | murah run 2: jenis jawaban tidak sesuai kunci (model menjawab 'ambiguous')<br>kuat run 1: jenis jawaban tidak sesuai kunci (model menjawab 'conflict')<br>kuat run 3: jenis jawaban tidak sesuai kunci (model menjawab 'conflict') |
| 10 | Kok tugas yang aku tulis di grup WA gak muncul ... | answer | Benar, Benar, Benar (3 dari 3) | Benar, Benar, Benar (3 dari 3) | - |
| 11 | Guru home visit perlu screen record latihan onb... | answer | Benar, Benar, Benar (3 dari 3) | Benar, Benar, Benar (3 dari 3) | - |
| 12 | Guru belum isi session log sampai tanggal gajia... | answer | Benar, Benar, Benar (3 dari 3) | Benar, Benar, Benar (3 dari 3) | - |
| 13 | Agent boleh kirim pesan follow up bebas ke oran... | answer | Benar, Benar, Benar (3 dari 3) | Benar, Benar, Benar (3 dari 3) | - |
| 14 | Berapa harga paket private 8 sesi? | unknown | Benar, Benar, Benar (3 dari 3) | Benar, Benar, Benar (3 dari 3) | - |
| 15 | Murid pindah guru, tapi di web guru barunya mur... | answer | Salah, Benar, Benar (2 dari 3) | Benar, Benar, Benar (3 dari 3) | murah run 1: jenis jawaban tidak sesuai kunci (model menjawab 'unknown') |
| 16 | Berapa murid aktif Kak Rina sekarang? | answer | Benar, Salah, Benar (2 dari 3) | Benar, Benar, Benar (3 dari 3) | murah run 2: sumber kurang/salah (model menjawab 'answer') |
| 17 | Sisa sesi Budi Santoso berapa? | ambiguous | Benar, Benar, Benar (3 dari 3) | Benar, Benar, Benar (3 dari 3) | - |
| 18 | Cherry udah bayar les bulan Desember belum? | ambiguous | Benar, Benar, Benar (3 dari 3) | Benar, Benar, Benar (3 dari 3) | - |
| 19 | Nomor 0812-0000-0109 itu murid siapa? | answer | Salah, Salah, Salah (0 dari 3) | Benar, Benar, Benar (3 dari 3) | murah run 1: kata kunci tidak ada (model menjawab 'answer')<br>murah run 2: kata kunci tidak ada (model menjawab 'answer')<br>murah run 3: kata kunci tidak ada (model menjawab 'answer') |
| 20 | Murid mana saja yang masih aktif tapi sisa sesi... | answer | Benar, Salah, Salah (1 dari 3) | Benar, Benar, Benar (3 dari 3) | murah run 2: kata kunci tidak ada (model menjawab 'answer')<br>murah run 3: sumber kurang/salah (model menjawab 'answer') |
| 21 | Dimas Prakoso gurunya siapa? | unknown | Salah, Salah, Salah (0 dari 3) | Salah, Salah, Salah (0 dari 3) | murah run 1: kata kunci tidak ada (model menjawab 'unknown')<br>murah run 2: kata kunci tidak ada (model menjawab 'unknown')<br>murah run 3: kata kunci tidak ada (model menjawab 'unknown')<br>kuat run 1: jenis jawaban tidak sesuai kunci (model menjawab 'ambiguous')<br>kuat run 2: jenis jawaban tidak sesuai kunci (model menjawab 'ambiguous')<br>kuat run 3: jenis jawaban tidak sesuai kunci (model menjawab 'ambiguous') |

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
