# Naskah video final (target 4:40, batas 5:00)

Tiga hal yang diminta: demo singkat, kenapa 2 model itu dan hasil ukurnya, dan apa yang dibangun duluan minggu depan untuk agent Data.

## Sebelum rekam

1. `export OPENROUTER_API_KEY=...` di terminal yang menjalankan server, lalu `python3 main.py serve`. Jangan tampilkan `.env` atau key di layar.
2. Buka web `http://localhost:8000`, klik **Reset demo** supaya panel usulan kosong.
3. Siapkan 2 tab: web, dan `results/results.md`. Font dibesarkan.
4. Latihan sekali dengan stopwatch.

---

## 0:00 - 0:20 Pembuka

> "Saya membangun otak mini untuk Musti Musik. Aturan tersebar di SOP, rapat, dan chat, dan data murid berantakan, jadi agent Data sering salah ambil data. Sistem ini menjawab dari aturan dan data, menyebut sumber, dan berani bilang tidak tahu, konflik, atau ambigu."

## 0:20 - 2:00 Demo (web, model `kuat`)

Tanya berurutan, tiap pertanyaan sekitar 20 detik:

1. **"Calon murid budgetnya 700 rb per bulan. Boleh free trial?"** → `conflict`, menyebut K08 dan K09.
   > "Dua aturan bertentangan. Sistem tidak memilih diam-diam, dia menyebut keduanya."
2. **"Sisa sesi Budi Santoso berapa?"** → `ambiguous`, dua kandidat M03 dan M17.
   > "Nama kembar dideteksi oleh kode, bukan ditebak model."
3. **"Cherry udah bayar les bulan Desember belum?"** → `ambiguous`, pembayaran Hendra Wijaya, kandidat M21 dan M08.
   > "Pembayaran atas nama orang tua. Sistem menyebut kemungkinan dan alasannya, tidak memutuskan sendiri."
4. **"Berapa harga paket private 8 sesi?"** → `unknown`.
   > "Tidak ada di aturan, jadi dia bilang tidak tahu. Tidak mengarang."

## 2:00 - 2:35 Kenapa data dibersihkan di kode

> "Datanya sengaja berantakan: format nomor beda, nama guru ditulis macam-macam, nama kembar. Saya bersihkan dan cocokkan di kode, lalu model hanya menerima hasilnya lewat tool. Ada tiga alasan. Hitungan seperti 'murid aktif Kak Rina' dihitung kode, jadi selalu sama. Ambiguitas tidak bisa dipilih diam-diam oleh model. Dan nomor HP di-mask sebelum masuk model, sesuai aturan K19."

## 2:35 - 3:30 Dua model dan hasil ukur (tampilkan `results/results.md`)

> "Saya pakai dua model lewat OpenRouter: gpt-oss-20b sebagai model murah, dan Claude Haiku 5.5 sebagai model kuat. Ganti model cukup mengubah satu baris di config, tidak ada pengetahuan yang tertanam di prompt."

Tampilkan tabel:

| Model | Run 1 | Run 2 | Run 3 | Biaya per 1.000 pertanyaan |
|---|---|---|---|---|
| murah: gpt-oss-20b | 71% | 81% | 81% | Rp1.714 |
| kuat: claude-haiku-5.5 | 100% | 95% | 90% | Rp8.942 |

> "Model kuat lebih akurat dan lebih stabil antar run. Model murah turun naik dan paling sering salah di soal data murid dan pembayaran. Selisih biayanya sekitar tujuh ribu rupiah per seribu pertanyaan, jadi untuk agent Data saya memilih model kuat."
>
> "Dua catatan jujur. Satu, penilaiannya otomatis berbasis kata kunci, jadi ada jawaban benar yang dinilai salah, misalnya soal nama Cherry. Dua, saya merevisi kunci soal 19 dan 21 setelah eval pertama, alasannya tertulis di docs, lalu menjalankan ulang eval penuh."

## 3:30 - 4:10 Update dari chat (web)

1. Klik **Proses chat 12 Des**. Tunjukkan dua usulan (K06 jadi 25 menit mulai 15 Des, dan tahan K09) dan daftar yang diabaikan (charger, "nanti dibahas di weekly", usulan trial Minggu).
   > "Sistem hanya mengusulkan, lengkap dengan kutipan bukti. Aturan belum berubah."
2. Tanya lagi soal budget 700 rb → masih `conflict`.
3. Approve usulan hold K09, tanya lagi → sekarang `answer`: boleh asal sudah isi kuis dan kirim video (K08).
   > "Setelah saya setujui, jawabannya berubah dari konflik menjadi boleh dengan syarat."

## 4:10 - 4:40 Kalau mulai kerja minggu depan

> "Untuk agent Data, saya bangun tiga hal berurutan. Pertama, lapisan pembersihan dan pencarian ambigu ini sebagai tool resmi di atas data asli, supaya agent tidak lagi menerima tabel mentah. Kedua, log yang menyembunyikan nomor HP dan mencatat sumber tiap jawaban, supaya bisa diaudit. Ketiga, eval harian dari pertanyaan nyata tim, supaya kita langsung tahu kalau akurasi turun. Terima kasih."

---

## Kalau waktu mepet, potong dari

Demo nomor 4 (unknown) dan penjelasan 2:00 - 2:35. Jangan potong bagian model dan hasil ukur.

## Cadangan jawaban kalau ditanya di 1on1

- "Kenapa model kuat, bukan yang murah?" → Akurasi dan stabilitasnya lebih baik di soal data, selisih biaya kecil.
- "Kenapa penilaiannya kata kunci?" → Murah, cepat, hasilnya sama tiap kali. Kelemahannya diparafrasekan, jadi soal yang salah terus dicek manual.
- "Kenapa kunci diubah?" → Soal 19 mewajibkan nama guru padahal tidak ditanya. Soal 21 punya dua jawaban jujur (tidak tahu atau ambigu). Dicatat di `docs/test-cases.md` bagian E.
