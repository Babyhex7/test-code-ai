# Naskah video (maks 5 menit)

1. (0:00-0:30) Masalah: aturan tersebar, data berantakan, agent Data salah ambil data.
2. (0:30-1:45) Demo `ask`: soal biasa (K03), konflik (budget 700 rb: K08 vs K09), ambigu (Budi Santoso, Cherry + pembayaran Hendra Wijaya), tidak tahu (harga paket 8 sesi), nomor 0812-0000-0109 -> Gita Lestari. Tunjukkan output tool `find_student`.
3. (1:45-2:30) Kenapa cleaning di kode, bukan serahkan tabel ke model (tabel di README).
4. (2:30-3:15) Dua model: kenapa dipilih, ganti model = 1 baris config, tabel hasil 3 run + biaya/1.000 soal.
5. (3:15-4:15) Update chat: `ingest-chat`, usulan U1/U2, yang diabaikan (Minggu, charger), rules.json belum berubah, `approve`, jawaban soal 4 dan 6 berubah.
6. (4:15-5:00) Minggu depan untuk agent Data: (a) normalisasi + pencarian ambigu sebagai tool resmi di atas data asli, bukan tabel mentah di prompt; (b) log mask nomor HP + audit tiap jawaban; (c) eval harian dari pertanyaan nyata tim.

Isi setelah eval dijalankan: alasan pilih 2 model dan angka akurasinya.
