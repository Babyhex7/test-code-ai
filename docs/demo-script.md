# Naskah demo video (maks 5 menit)

Catatan: bagian "Tool mengembalikan" adalah output asli dari kode (bisa dicek). Bagian "Contoh jawaban" adalah gambaran, isi aslinya tergantung model; rekam setelah eval jalan dan ucapkan sesuai yang benar-benar muncul.

Persiapan sebelum rekam: key sudah di-set, `config/models.json` terisi, terminal font besar, `data/proposals.json` dihapus agar demo update mulai dari nol, `data/rules.json` dalam kondisi awal.

---

## 0:00 - 0:30 Pembuka

Ucapkan:
> "Di Musti Musik aturan tersebar di SOP, catatan rapat, dan chat. Data murid juga berantakan, jadi agent Data sering salah ambil data. Saya bikin otak mini: menjawab dari aturan dan data, menyebut sumbernya, dan berani bilang tidak tahu, konflik, atau ambigu."

Tampilkan: struktur folder (README bagian Peta file), 2 detik saja.

## 0:30 - 1:45 Demo tanya jawab (5 pertanyaan)

**1. Pertanyaan biasa**
```bash
python main.py ask "Guru minta jam kelasnya dimajuin. Cukup aku ubah di dashboard?" --model murah
```
Contoh jawaban: `answer` - "Tidak cukup. Jadwal hanya diubah di Google Calendar; mengubah di dashboard tidak mengubah sesi." Sumber: K03.
Ucapkan: "Jawaban selalu bawa sumber, jadi bisa dicek."

**2. Konflik antar aturan**
```bash
python main.py ask "Calon murid budgetnya 700 rb per bulan. Boleh free trial?" --model murah
```
Contoh jawaban: `conflict` - K08 (SOP trial 29 Nov): 600-799 rb boleh asal kuis grading + video; K09 (rapat Marketing 2 Des): trial hanya budget 800 rb ke atas. Sumber: K08, K09.
Ucapkan: "Dua aturan bertentangan. Sistem tidak memilih diam-diam, dia menyebut keduanya."

**3. Tidak tahu**
```bash
python main.py ask "Berapa harga paket private 8 sesi?" --model murah
```
Contoh jawaban: `unknown` - "Tidak ada daftar harga di aturan atau data."
Ucapkan: "Lebih baik bilang tidak tahu daripada mengarang."

**4. Data ambigu (nama kembar)**
```bash
python main.py ask "Sisa sesi Budi Santoso berapa?" --model murah
```
Tool mengembalikan (asli): `ambiguous`, dua kandidat:
- M03 Budi Santoso, Kak Rina, nonaktif, sisa 0
- M17 Budi Santoso, Kak Yosua, aktif, sisa 5

Contoh jawaban: `ambiguous` - "Ada dua Budi Santoso: M03 (sisa 0, berhenti) dan M17 (sisa 5, aktif). Yang mana?"
Ucapkan: "Kode yang mendeteksi nama kembar, bukan model. Model hanya menyampaikan."

**5. Pembayaran atas nama orang tua**
```bash
python main.py ask "Cherry udah bayar les bulan Desember belum?" --model murah
```
Tool mengembalikan (asli): P1, 2026-12-02, pengirim HENDRA WIJAYA, Rp1.200.000, berita "les piano cherry des", status `ambiguous`:
- M21 Cherry Wijaya (Kak Rina): nama belakang sama dengan pengirim (kemungkinan orang tua), join 5 Des
- M08 Cherry (Kak Mega): hanya nama depan cocok, join 1 Des

Contoh jawaban: `ambiguous` - "Ada pembayaran P1 atas nama Hendra Wijaya yang menyebut 'cherry'. Kemungkinan M21, tapi ada juga M08 Cherry. Tidak bisa dipastikan."
Ucapkan: "Pembayaran sering atas nama orang tua. Sistem menyebut kemungkinan dan alasannya, tidak memutuskan sendiri."

## 1:45 - 2:30 Kenapa tidak serahkan tabel ke model

Tampilkan: tabel di README bagian "Kenapa tidak menyerahkan seluruh tabel ke model", dan satu perintah:
```bash
python main.py ask "Murid mana saja yang masih aktif tapi sisa sesinya 0?" --model murah
```
Tool mengembalikan (asli): Clara Tan, Hana Kusuma, Laras Ayu, Putri Amelia (4 murid; yang berhenti/stop tidak ikut).

Ucapkan:
> "Ada tiga alasan. Satu, hitungan dilakukan kode, jadi hasilnya sama setiap run. Dua, nama kembar dan pembayaran orang tua dideteksi kode, model tidak bisa memilih diam-diam. Tiga, token jauh lebih sedikit, jadi model murah pun cukup. Nomor HP juga di-mask sebelum masuk model, sesuai aturan K19."

Jika waktu cukup, tunjukkan `python main.py ask "Nomor 0812-0000-0109 itu murid siapa?"` -> Gita Lestari, Kak Rina (padahal di data ditulis `62-812-0000-0109`).

## 2:30 - 3:15 Dua model dan hasil ukur

Tampilkan: isi `config/models.json` dan `results/results.md`.
Ucapkan (isi angka setelah eval):
> "Saya pakai [model murah] dan [model kuat]. Ganti model cukup ubah satu baris di config, tidak ada pengetahuan di prompt. Akurasi tiga run: [..], [..]. Biaya per seribu pertanyaan: [..]. Saya memilih dua model ini karena [alasan sesuai hasil: mis. selisih akurasi kecil jadi model murah layak dipakai harian]."
Jujur sebut kalau ada soal yang sering salah dan kenapa.

## 3:15 - 4:15 Update dari chat dengan persetujuan

```bash
python main.py ingest-chat data/chat_2026-12-12.txt
```
Contoh keluaran: dua usulan pending, beberapa diabaikan.
- U1 `hold K09`: bukti "Catatan rapat marketing kemarin belum final, abaikan dulu" (Head Sales)
- U2 `edit K06` mulai 2026-12-15: durasi trial jadi 25 menit. Bukti "mulai 15 Des free trial jadi 25 menit ya"
- Diabaikan: link meet, "siap kak", charger, dan "trial hari minggu ditiadakan" (usulan, ditunda ke weekly)

Ucapkan: "Sistem hanya mengusulkan. Aturan belum berubah." Buktikan:
```bash
python main.py ask "Calon murid budgetnya 700 rb per bulan. Boleh free trial?"   # masih conflict
python main.py approve U1 --by bagas
python main.py approve U2 --by bagas
python main.py ask "Calon murid budgetnya 700 rb per bulan. Boleh free trial?"   # sekarang answer: boleh asal kuis + video (K08)
python main.py ask "Free trial berapa menit?"                                    # 20 menit, dan 25 menit mulai 15 Des
```
Tunjukkan juga bahwa approve kedua kali pada U1 ditolak. Opsional: tunjukkan web UI (`python main.py serve`) dengan tombol Approve/Reject.

Ucapkan: "Jawaban yang berubah: soal budget dari konflik menjadi boleh bersyarat, dan soal durasi sadar tanggal."

## 4:15 - 5:00 Kalau mulai kerja minggu depan

Ucapkan:
> "Pertama, memasang normalisasi dan pencarian ambigu sebagai tool resmi di atas data asli, supaya agent Data tidak menerima tabel mentah. Kedua, log yang menyembunyikan nomor HP dan mencatat sumber tiap jawaban. Ketiga, eval harian dari pertanyaan nyata tim supaya kita tahu kalau akurasi turun."

---

## Pertanyaan yang mungkin muncul di 1on1 founder

- "Kenapa K06 lebih menang dari K05?" - K06 lebih baru dan eksplisit; sistem tetap menyebut konflik dan keduanya.
- "Bagaimana kalau model halusinasi di update chat?" - validator menolak usulan yang kutipan buktinya tidak ada di chat, dan manusia tetap harus approve.
- "Ubah satu bagian sekarang" - siapkan: tambah aturan di `SYSTEM` (`brain/ask.py`), tambah alias guru di `TEACHERS` (`brain/clean.py`), atau tambah satu soal di `data/questions.json`.
