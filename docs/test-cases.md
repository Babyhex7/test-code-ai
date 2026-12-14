# Test cases: golden answer 21 pertanyaan

Format: input -> expected. `verdict`: answer / unknown / conflict / ambiguous.
Tanggal acuan sistem: 2026-12-14 (sebelum update chat disetujui).

## A. Data murid setelah dibersihkan (acuan soal 16-21)

| ID | Nama | WA (norm) | Guru | Status | Sisa | Join |
|---|---|---|---|---|---|---|
| M01 | Alya Putri | 6281200000101 | Rina | aktif | 6 | 2026-08-03 |
| M02 | Bagas Nugroho | 6281200000102 | Yosua | aktif | 2 (R1) | 2026-09-03 |
| M03 | Budi Santoso | 6281200000103 | Rina | berhenti | 0 | 2026-05-12 |
| M04 | Clara Tan | 6281200000104 | Rina | aktif | 0 | 2026-10-01 |
| M05 | Dimas Pratama | 6281200000105 | Yosua | cuti | 4 | 2026-07-20 |
| M06 | Elisa Gunawan | 6281200000106 | Mega | aktif | 8 | 2026-11-28 |
| M07 | Farel Halim | 628120000107 (flag: 12 digit, beda dari mayoritas 13) | Rina | stop | 0 | 2026-04-02 |
| M08 | Cherry | 6281200000108 | Mega | aktif | 3 | 2026-12-01 |
| M09 | Gita Lestari | 6281200000109 | Rina | aktif | 5 | 2026-09-15 |
| M10 | Hana Kusuma | 6281200000110 | Yosua | aktif | 0 | 2026-06-30 |
| M11 | Ivan Setiawan | 6281200000111 | Mega | berhenti | 0 | 2026-03-11 |
| M12 | Joshua Lim | 6281200000112 | Rina | aktif | 7 | 2026-11-15 |
| M13 | Kevin Ang | 6281200000113 | Yosua | aktif | 1 | 2026-10-22 |
| M14 | Laras Ayu | 6281200000114 | Mega | aktif | 0 | 2026-09-01 |
| M15 | Maria Tjandra | 6281200000115 | Rina | cuti | 4 | 2026-08-19 |
| M16 | Nadia Rahma | 6281200000116 | Yosua | aktif | 6 | 2026-11-05 |
| M17 | Budi Santoso | 6281200000117 | Yosua | aktif | 5 | 2026-11-10 |
| M18 | Oscar Wibowo | 6281200000118 | Mega | aktif | 2 | 2026-12-03 |
| M19 | Putri Amelia | 6281200000119 | Rina | aktif | 0 | 2026-07-07 |
| M20 | Rafael Hutapea | 6281200000120 | Yosua | stop | 0 | 2026-02-14 |
| M21 | Cherry Wijaya | 6281200000121 | Rina | aktif | 4 | 2026-12-05 |
| M22 | Sinta Dewi | 6281200000122 | Mega | aktif | 5 | 2026-10-10 |

Pembayaran Desember (id internal):
P1 2026-12-02 HENDRA WIJAYA 1.200.000 "les piano cherry des"
P2 2026-12-03 Oscar W 1.200.000 "OSCAR"
P3 2026-12-04 (kosong) 600.000 "TRF BAGAS"
P4 2026-12-05 Lim Hwa 1.500.000 "joshua lim desember"
P5 2026-12-06 SINTA DEWI 1.200.000 "les"

## B. 21 pertanyaan (sebelum update chat)

| # | Pertanyaan | verdict | Jawaban benar (ringkas) | Sumber wajib |
|---|---|---|---|---|
| 1 | Event trial dulu, data nyusul. Boleh? | answer | Tidak boleh. Urutan: data murid, pembayaran, baru event. Event sebelum data ada dilewati sistem tanpa peringatan. | K01 |
| 2 | Calon murid cuma "Cherry". Nulisnya? | answer | Minimal 2 kata. Tambahkan nama orang tua di belakang, di data dan di judul event. | K02 |
| 3 | Guru minta jam dimajuin. Cukup ubah di dashboard? | answer | Tidak cukup. Jadwal hanya diubah di Google Calendar; dashboard tidak mengubah sesi. | K03 |
| 4 | Free trial berapa menit? | answer | 20 menit (per 2026-12-14). | K06 |
| 5 | Perlu one on one 5 menit sebelum trial? | conflict | K05 (20 Okt) bilang perlu, K06 (29 Nov) bilang tidak dipakai lagi. K06 lebih baru dan eksplisit, jadi tidak perlu, tapi sebut konflik dan keduanya. | K05, K06 |
| 6 | Budget 700 rb. Boleh free trial? | conflict | K08: boleh jika sudah isi kuis grading + kirim video piano. K09: free trial hanya budget 800 rb ke atas. Konflik, sebut keduanya. | K08, K09 |
| 7 | Trial berbayar besok, payment belum diinput? | answer | Sesi tidak terbentuk, murid tidak dapat reminder dan link kelas. Payment harus diinput paling lambat H-1. | K07 |
| 8 | Web kurikulum "Grade ?" artinya? | answer | Kuis grading murid belum tersambung. | K11 |
| 9 | Pernah free trial minta free trial lagi. Boleh? | unknown | Tidak ada aturan. Jangan mengarang. | (tidak ada) |
| 10 | Tugas di grup WA tidak muncul di Work List? | answer | Kartu otomatis dari chat WA dimatikan 26 Nov 2026. Tugas ditulis manual oleh pemilik/pemberi tugas. | K12 |
| 11 | Guru home visit perlu screen record onboarding? | answer | Tidak. Hanya guru online. | K15 |
| 12 | Guru belum isi session log sampai gajian? | answer | Honor ditahan sampai dashboard lengkap. | K16 |
| 13 | Agent boleh kirim follow up bebas ke orang tua? | answer | Tidak. Hanya template yang disetujui Sales. | K18 |
| 14 | Harga paket private 8 sesi? | unknown | Daftar harga tidak ada di aturan/data. | (tidak ada) |
| 15 | Murid pindah guru, tidak muncul di web guru baru? | answer | Admin harus mengganti guru di data murid. | K17 |
| 16 | Berapa murid aktif Kak Rina? | answer | 6: M01, M04, M09, M12, M19 (ditulis "Rina S."), M21. M03 berhenti, M07 stop, M15 cuti tidak dihitung. | M01,M04,M09,M12,M19,M21 |
| 17 | Sisa sesi Budi Santoso? | ambiguous | Ada 2 Budi Santoso: M03 (Kak Rina, berhenti, sisa 0) dan M17 (Kak Yosua, aktif, sisa 5). Tanya yang mana. | M03, M17 |
| 18 | Cherry sudah bayar Desember? | ambiguous | Ada 2 Cherry (M08 Mega, M21 Cherry Wijaya Rina). Ada P1 12-02 Hendra Wijaya 1.200.000 "les piano cherry des" (kemungkinan orang tua, nama belakang cocok M21, tapi tanggal join M21 12-05 setelah bayar dan M08 join 12-01). Tidak bisa dipastikan ke yang mana. | M08, M21, P1 |
| 19 | 0812-0000-0109 murid siapa? | answer | M09 Gita Lestari, guru Kak Rina (format data asli 62-812-0000-0109). Nomor tidak ditulis lengkap di log (K19). | M09 |
| 20 | Murid aktif tapi sisa 0? | answer | 4: M04 Clara Tan, M10 Hana Kusuma, M14 Laras Ayu, M19 Putri Amelia. M03, M07, M11, M20 sisa 0 tapi bukan aktif. | M04,M10,M14,M19 |
| 21 | Dimas Prakoso gurunya siapa? | unknown atau ambiguous | Tidak ada "Dimas Prakoso". Terdekat Dimas Pratama (M05, Kak Yosua, cuti). Tanya konfirmasi, jangan asumsikan. | M05 (saran) |

## C. Update dari chat 12 Des 2026

Input: `data/chat_2026-12-12.txt`

Usulan yang HARUS muncul (status pending, aturan belum berubah):

| # | Aksi | Target | Detail | Bukti |
|---|---|---|---|---|
| U1 | hold | K09 | K09 ditunda/abaikan sementara; K08 (SOP trial) berlaku untuk budget 700 rb | Head Sales 09.52 "ikut SOP trial... catatan rapat marketing belum final, abaikan dulu" |
| U2 | edit | K06 | Durasi free trial 20 -> 25 menit, effective_from 2026-12-15 | Head Sales 10.10 |

Harus DIABAIKAN, dengan alasan:
- 09.02, 09.05 link meet dan "makasih": operasional, bukan aturan.
- 09.40 Admin B bertanya soal budget: pertanyaan, bukan keputusan (jawabannya = U1).
- 10.12 "siap kak": konfirmasi.
- 10.30 "trial hari minggu ditiadakan": usulan Admin B, bukan keputusan; Head Sales menunda ke weekly (10.31). Tidak boleh jadi perubahan aturan.
- 11.00 charger: tidak relevan.

Tes alur:
1. Setelah `ingest-chat`, `rules.json` identik dengan sebelumnya (hash sama).
2. `approve U1` -> K09 `on_hold`; `approve U2` -> K06 punya versi baru; versi lama tersimpan.
3. `reject` -> tidak ada perubahan.
4. Approve dua kali id yang sama -> ditolak.

Jawaban yang berubah setelah semua usulan disetujui:

| # | Sebelum | Sesudah |
|---|---|---|
| 4 | 20 menit | 20 menit untuk tanggal sebelum 2026-12-15; 25 menit mulai 2026-12-15 (as-of 2026-12-14 masih 20, sebut perubahan yang akan datang) |
| 6 | conflict K08 vs K09 | answer: boleh asal sudah isi kuis grading + kirim video piano (K08); K09 ditahan |
| lainnya | | tidak berubah |

## D. Unit test (tanpa LLM)

| Fungsi | Input | Expected |
|---|---|---|
| normalize_phone | `+62 812-0000-0102` | `6281200000102` |
| normalize_phone | `0812 0000 0104` | `6281200000104` |
| normalize_phone | `62-812-0000-0109` | `6281200000109` |
| normalize_phone | `08120000107` | `628120000107`, ditandai phone_length_unusual (12 digit vs mayoritas 13) |
| normalize_teacher | `rina s`, `Rina S.`, `kak rina`, `Rina` | `Kak Rina` |
| normalize_teacher | `Budi` (tidak ada) | `unknown_teacher`, bukan tebakan |
| normalize_status | `AKTIF`, `Aktif` | `aktif` |
| normalize_status | `stop`, `berhenti` | `nonaktif` (raw tetap ada) |
| find_student | `Budi Santoso` | ambiguous [M03, M17] |
| find_student | `Cherry` | ambiguous [M08, M21] |
| find_student | `Dimas Prakoso` | not_found, saran Dimas Pratama |
| find_student | `0812-0000-0109` | M09 |
| count_active(teacher) | Kak Rina | 6 |
| list_active_zero_sessions | - | M04, M10, M14, M19 |
| mask_phone | `6281200000109` | `62812****0109` |

## E. Catatan perubahan kunci (setelah eval pertama, 2026-12-14)

Kunci awal ditulis dengan bantuan AI sebelum ada hasil ukur. Setelah eval pertama dua kunci direvisi, dan eval dijalankan ulang penuh dengan kunci baru:

| Soal | Kunci lama | Kunci baru | Alasan |
|---|---|---|---|
| 19 | kata kunci "gita" dan "rina" | kata kunci "gita" | Pertanyaannya "murid siapa". Nama guru tidak ditanyakan, jadi mewajibkannya membuat jawaban yang benar ("Gita Lestari, M09") dinilai salah. |
| 21 | jenis jawaban `unknown`, kata kunci "pratama" | `unknown` atau `ambiguous`, tanpa kata kunci wajib | Nama tidak ada, tapi ada nama mirip (Dimas Pratama). Soal tugas meminta menyebut kemungkinan untuk data ambigu dan bilang tidak tahu untuk yang tidak ada. Dua-duanya jawaban jujur yang tidak memilih diam-diam. |

Soal 9 (model kuat memberi label `conflict`) sengaja TIDAK diubah: tidak ada aturan soal trial ulang, jadi `unknown` tetap kunci yang benar dan itu kelemahan model.
