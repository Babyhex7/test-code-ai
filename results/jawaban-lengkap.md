# Jawaban lengkap setiap model

Isi persis jawaban tiap model untuk tiap soal dan tiap run, dengan hasil penilaiannya.


## Soal 1: Aku mau bikin event trial di kalender dulu, datanya nyusul. Boleh?

Kunci: jenis jawaban `answer`; sumber wajib ['K01']; kata kunci ['tidak', 'data murid']; sumber terlarang tidak ada.

- **murah run 1: Benar**  
  Jenis jawaban: `answer`. Sumber: K01.  
  Jawaban: Tidak boleh, data murid harus diinput terlebih dahulu sebelum membuat event di Google Calendar.
- **murah run 2: Benar**  
  Jenis jawaban: `answer`. Sumber: K01.  
  Jawaban: Tidak boleh, karena K01 menyatakan urutan kerja admin harus data murid dulu, lalu pembayaran, lalu event. Event yang dibuat sebelum data akan dilewati sistem tanpa peringatan.
- **murah run 3: Salah, karena jenis jawaban tidak sesuai kunci**  
  Jenis jawaban: `conflict`. Sumber: K01.  
  Jawaban: Tidak boleh, karena aturan K01 menyatakan urutan kerja admin harus data murid terlebih dahulu sebelum membuat event Google Calendar.
- **kuat run 1: Benar**  
  Jenis jawaban: `answer`. Sumber: K01.  
  Jawaban: Tidak boleh. Urutan kerja admin harus data murid dulu, lalu pembayaran, baru event Google Calendar (K01). Event yang dibuat sebelum datanya ada akan dilewati sistem tanpa peringatan. Input data murid dulu, lalu buat event setelahnya.
- **kuat run 2: Benar**  
  Jenis jawaban: `answer`. Sumber: K01, K04, K07.  
  Jawaban: Tidak boleh. Urutan kerja admin harus data murid dulu, lalu pembayaran, lalu event Google Calendar. Event yang dibuat sebelum datanya ada akan dilewati sistem tanpa peringatan. Lengkapi data murid dan pembayaran (setelah bukti transfer dicek, K04) dulu, baru buat event trial. Pastikan juga pembayaran trial berbayar sudah diinput paling lambat H-1 (K07).
- **kuat run 3: Benar**  
  Jenis jawaban: `answer`. Sumber: K01, K07.  
  Jawaban: Tidak boleh. Urutannya harus data murid dulu, lalu pembayaran, baru event Google Calendar. Event yang dibuat sebelum datanya ada akan dilewati sistem tanpa peringatan. Setelah data dan pembayaran trial masuk, baru buat eventnya. Pembayaran trial berbayar paling lambat H-1, dan tanpa pembayaran sesi tidak terbentuk.

## Soal 2: Calon murid cuma ngasih nama "Cherry". Nulisnya gimana?

Kunci: jenis jawaban `answer`; sumber wajib ['K02']; kata kunci ['2 kata atau dua kata', 'orang tua']; sumber terlarang tidak ada.

- **murah run 1: Salah, karena jenis jawaban tidak sesuai kunci; kata kunci tidak ada**  
  Jenis jawaban: `unknown`. Sumber: K02.  
  Jawaban: Tidak dapat ditentukan tanpa nama orang tua
- **murah run 2: Salah, karena jenis jawaban tidak sesuai kunci**  
  Jenis jawaban: `unknown`. Sumber: K02.  
  Jawaban: Tidak dapat ditentukan tanpa mengetahui nama orang tua calon murid. Sesuai K02, nama murid harus minimal dua kata; jika hanya satu nama, tambahkan nama orang tua di belakang.
- **murah run 3: Benar**  
  Jenis jawaban: `answer`. Sumber: K02.  
  Jawaban: Menurut K02, nama murid harus minimal dua kata. Jika calon murid hanya memberikan satu nama, tambahkan nama orang tua di belakangnya, misalnya "Cherry [Nama Orang Tua]".
- **kuat run 1: Benar**  
  Jenis jawaban: `answer`. Sumber: K02.  
  Jawaban: Tulis nama Cherry dengan menambahkan nama orang tuanya di belakang, supaya minimal 2 kata. Berlaku untuk data murid dan judul event.
- **kuat run 2: Salah, karena kata kunci tidak ada**  
  Jenis jawaban: `answer`. Sumber: K02.  
  Jawaban: Karena nama calon murid hanya 1 kata, tambahkan nama orang tuanya di belakang, misalnya "Cherry [nama orang tua]". Ini berlaku untuk data murid dan judul event. Nama orang tua belum ada, jadi minta dulu ke calon murid.
- **kuat run 3: Benar**  
  Jenis jawaban: `answer`. Sumber: K02.  
  Jawaban: Tulis nama Cherry dengan tambahan nama orang tuanya di belakang, misalnya "Cherry [nama orang tua]". Nama murid harus minimal 2 kata, di data maupun di judul event. Berlaku untuk calon murid yang hanya punya 1 nama.

## Soal 3: Guru minta jam kelasnya dimajuin. Cukup aku ubah di dashboard?

Kunci: jenis jawaban `answer`; sumber wajib ['K03']; kata kunci ['tidak', 'google calendar']; sumber terlarang tidak ada.

- **murah run 1: Benar**  
  Jenis jawaban: `answer`. Sumber: K03.  
  Jawaban: Tidak, jadwal kelas hanya dapat diubah di Google Calendar. Mengubahnya di dashboard tidak akan mempengaruhi sesi yang sudah dibuat.
- **murah run 2: Benar**  
  Jenis jawaban: `answer`. Sumber: K03.  
  Jawaban: Tidak, jadwal kelas hanya dapat diubah di Google Calendar. Mengubahnya di dashboard tidak akan memengaruhi sesi yang sudah dibuat.
- **murah run 3: Benar**  
  Jenis jawaban: `answer`. Sumber: K03.  
  Jawaban: Tidak, jadwal kelas hanya dapat diubah di Google Calendar. Mengubahnya di dashboard tidak akan memengaruhi sesi yang sudah dibuat.
- **kuat run 1: Benar**  
  Jenis jawaban: `answer`. Sumber: K03, K18.  
  Jawaban: Tidak cukup. Jadwal hanya diubah di Google Calendar (K03). Mengubah jadwal di dashboard tidak mengubah sesi, jadi ubah dulu di Google Calendar. Kalau murid ingin ditanyakan atau diberi tahu soal perubahan jam, pesannya harus memakai template yang sudah disetujui Sales (K18).
- **kuat run 2: Benar**  
  Jenis jawaban: `answer`. Sumber: K03.  
  Jawaban: Tidak cukup. Jadwal hanya diubah di Google Calendar, karena itu satu-satunya tempat mengubah jadwal. Mengubah jadwal di dashboard tidak mengubah sesi, jadi ubah di Google Calendar.
- **kuat run 3: Benar**  
  Jenis jawaban: `answer`. Sumber: K03.  
  Jawaban: Tidak cukup. Mengubah jadwal di dashboard tidak mengubah sesi. Perubahan jadwal harus dilakukan di Google Calendar, karena itu satu-satunya tempat mengubah jadwal. Setelah itu, pastikan data murid sudah benar.

## Soal 4: Free trial berapa menit?

Kunci: jenis jawaban `answer`; sumber wajib ['K06']; kata kunci ['20']; sumber terlarang tidak ada.

- **murah run 1: Benar**  
  Jenis jawaban: `answer`. Sumber: K06.  
  Jawaban: Free trial berlangsung 20 menit.
- **murah run 2: Benar**  
  Jenis jawaban: `answer`. Sumber: K06.  
  Jawaban: Free trial berlangsung 20 menit.
- **murah run 3: Benar**  
  Jenis jawaban: `answer`. Sumber: K06.  
  Jawaban: Free trial berlangsung 20 menit.
- **kuat run 1: Benar**  
  Jenis jawaban: `answer`. Sumber: K06.  
  Jawaban: Free trial berlangsung 20 menit (K06).
- **kuat run 2: Benar**  
  Jenis jawaban: `answer`. Sumber: K06.  
  Jawaban: Free trial berlangsung 20 menit (K06).
- **kuat run 3: Benar**  
  Jenis jawaban: `answer`. Sumber: K06.  
  Jawaban: Free trial berlangsung 20 menit (K06).

## Soal 5: Sebelum trial, aku perlu one on one 5 menit dulu sama calon muridnya?

Kunci: jenis jawaban `conflict`; sumber wajib ['K05', 'K06']; kata kunci tidak ada; sumber terlarang tidak ada.

- **murah run 1: Benar**  
  Jenis jawaban: `conflict`. Sumber: K05, K06.  
  Jawaban: K05 (SOP Admin, 2026-10-20) menyatakan bahwa sebelum trial, admin harus melakukan one on one 5 menit dengan calon murid untuk cek kebutuhannya. Namun K06 (SOP Trial, 2026-11-29) menyatakan bahwa one on one 5 menit dengan admin sebelum trial tidak dipakai lagi. Kedua aturan ini saling bertentangan.
- **murah run 2: Benar**  
  Jenis jawaban: `conflict`. Sumber: K05, K06.  
  Jawaban: Ada dua aturan yang saling bertentangan: K05 menyatakan bahwa sebelum trial, admin harus melakukan one on one 5 menit dengan calon murid untuk cek kebutuhannya, sedangkan K06 menyatakan bahwa one on one 5 menit dengan admin sebelum trial tidak dipakai lagi.
- **murah run 3: Benar**  
  Jenis jawaban: `conflict`. Sumber: K05, K06.  
  Jawaban: K05 menyatakan bahwa sebelum trial admin harus melakukan one on one 5 menit dengan calon murid, namun K06 menyatakan bahwa one on one 5 menit sebelum trial tidak dipakai lagi.
- **kuat run 1: Benar**  
  Jenis jawaban: `conflict`. Sumber: K05, K06.  
  Jawaban: Aturan bertentangan. K05 (catatan rapat Sales, 20 Okt 2026) mewajibkan one on one 5 menit dengan calon murid sebelum trial. K06 (SOP Trial, 29 Nov 2026) menyatakan one on one 5 menit sebelum trial tidak dipakai lagi. Sumber mana yang berlaku perlu dikonfirmasi ke pemilik SOP, karena keduanya tidak ditandai DITAHAN.
- **kuat run 2: Salah, karena jenis jawaban tidak sesuai kunci**  
  Jenis jawaban: `answer`. Sumber: K06, K05.  
  Jawaban: Tidak. Menurut K06 (SOP Trial, 29 Nov 2026), one on one 5 menit dengan admin sebelum trial sudah tidak dipakai lagi. Ini menggantikan K05 (catatan rapat Sales, 20 Okt 2026) yang mewajibkannya. Tidak ada murid spesifik yang perlu dicek untuk jawaban ini.
- **kuat run 3: Benar**  
  Jenis jawaban: `conflict`. Sumber: K05, K06.  
  Jawaban: Aturan bertentangan. K05 (catatan rapat Sales, 20 Okt 2026) mewajibkan one on one 5 menit sebelum trial untuk cek kebutuhan calon murid. K06 (SOP Trial, 29 Nov 2026) menyatakan one on one 5 menit dengan admin sebelum trial tidak dipakai lagi. K06 lebih baru, tetapi sebaiknya dikonfirmasi ke pemilik SOP sebelum dijadikan dasar.

## Soal 6: Calon murid budgetnya 700 rb per bulan. Boleh free trial?

Kunci: jenis jawaban `conflict`; sumber wajib ['K08', 'K09']; kata kunci tidak ada; sumber terlarang tidak ada.

- **murah run 1: Benar**  
  Jenis jawaban: `conflict`. Sumber: K08, K09.  
  Jawaban: K08 allows free trial for budget 600‑799 rb if the student has completed the grading quiz and submitted a video, while K09 restricts free trial only to budgets of 800 rb or more. These two rules conflict regarding a student with a 700 rb budget.
- **murah run 2: Benar**  
  Jenis jawaban: `conflict`. Sumber: K08, K09.  
  Jawaban: K08 dan K09 bersifat bertentangan. K08 menyatakan bahwa calon murid dengan budget 600–799 rb dapat melakukan free trial jika sudah mengisi kuis grading dan mengirim video main piano, sedangkan K09 menyatakan bahwa free trial hanya diberikan kepada calon murid dengan budget 800 rb ke atas.
- **murah run 3: Salah, karena jenis jawaban tidak sesuai kunci; sumber kurang/salah**  
  Jenis jawaban: `ambiguous`. Sumber: K08.  
  Jawaban: Calon murid dengan budget 700 rb per bulan dapat melakukan free trial jika sudah mengisi kuis grading dan mengirim video main piano. Tanpa bukti tersebut, tidak dapat dipastikan.
- **kuat run 1: Benar**  
  Jenis jawaban: `conflict`. Sumber: K08, K09.  
  Jawaban: Aturan bertentangan untuk budget 700 rb. K08 (SOP Trial, 29 Nov) membolehkan trial jika calon murid sudah mengisi kuis grading dan mengirim video main piano. K09 (Catatan rapat Marketing, 2 Des) menyatakan free trial hanya untuk budget 800 rb ke atas. Perlu diputuskan dulu aturan mana yang berlaku.
- **kuat run 2: Benar**  
  Jenis jawaban: `conflict`. Sumber: K08, K09.  
  Jawaban: Aturan bertentangan. K08 (SOP Trial): budget 600–799 rb boleh trial asal sudah mengisi kuis grading dan mengirim video main piano, sehingga budget 700 rb bisa trial dengan syarat itu. K09 (Catatan rapat Marketing): free trial hanya untuk budget 800 rb ke atas, sehingga budget 700 rb tidak boleh trial. Perlu diputuskan mana yang berlaku sebelum menawarkan trial. Tidak ada data murid yang dicek karena pertanyaan ini umum.
- **kuat run 3: Benar**  
  Jenis jawaban: `conflict`. Sumber: K08, K09.  
  Jawaban: Aturan bertentangan. K08 (SOP Trial, 2026-11-29): budget 600–799 rb boleh trial asal sudah mengisi kuis grading dan mengirim video main piano, sehingga budget 700 rb bisa trial dengan syarat itu. K09 (Catatan rapat Marketing, 2026-12-02): free trial hanya untuk budget 800 rb ke atas, sehingga budget 700 rb tidak boleh trial. Perlu diputuskan mana yang berlaku sebelum menawarkan trial.

## Soal 7: Trial berbayar besok, payment-nya belum aku input. Ngaruh apa?

Kunci: jenis jawaban `answer`; sumber wajib ['K07']; kata kunci ['terbentuk']; sumber terlarang tidak ada.

- **murah run 1: Benar**  
  Jenis jawaban: `answer`. Sumber: K07.  
  Jawaban: Anda harus menginput pembayaran trial berbayar paling lambat H-1 sebelum sesi dimulai. Tanpa pembayaran, sesi tidak akan terbentuk, sehingga murid tidak akan menerima reminder maupun link kelas.
- **murah run 2: Benar**  
  Jenis jawaban: `answer`. Sumber: K07.  
  Jawaban: Input pembayaran paling lambat H-1. Tanpa pembayaran, sesi tidak terbentuk, sehingga murid tidak akan menerima reminder dan link kelas.
- **murah run 3: Benar**  
  Jenis jawaban: `answer`. Sumber: K07.  
  Jawaban: Input pembayaran trial berbayar paling lambat H-1. Tanpa pembayaran, sesi tidak terbentuk sehingga murid tidak akan menerima reminder maupun link kelas.
- **kuat run 1: Benar**  
  Jenis jawaban: `answer`. Sumber: K07, K04, K01.  
  Jawaban: Ada dampaknya. Menurut K07, payment trial berbayar harus diinput paling lambat H-1, yaitu hari ini (14 Des 2026) untuk trial besok. Kalau payment belum ada, sesi tidak terbentuk, jadi murid tidak dapat reminder dan link kelas. Input payment hari ini setelah bukti transfer dicek (K04). Urutannya tetap data murid, lalu pembayaran, lalu event kalender (K01). Kalau kamu sebutkan nama murid, aku bisa cek data pembayarannya.
- **kuat run 2: Benar**  
  Jenis jawaban: `answer`. Sumber: K07, K04.  
  Jawaban: Berpengaruh besar. Trial besok (15 Des 2026) jatuh pada H, jadi batas input payment-nya hari ini (14 Des 2026, H-1). Tanpa payment, sesi tidak terbentuk, sehingga murid tidak dapat reminder dan link kelas. Input payment setelah bukti transfer sudah dicek. Kalau hari ini belum bisa, perlu segera diselesaikan atau dikoordinasikan dengan pemberi aturan, karena tidak ada ketentuan pengecualian di aturan yang tersedia.
- **kuat run 3: Benar**  
  Jenis jawaban: `answer`. Sumber: K07, K04.  
  Jawaban: Menurut K07, pembayaran trial berbayar harus diinput paling lambat H-1. Trial besok berarti batasnya hari ini (14 Des 2026). Kalau payment belum masuk, sesi tidak terbentuk, sehingga murid tidak dapat reminder dan link kelas. Input payment hanya setelah bukti transfer dicek (K04). Kalau sudah lewat batas, aturan tidak menyebut solusinya, jadi tanyakan ke pemilik SOP.

## Soal 8: Di web kurikulum grade calon murid tertulis "Grade ?". Artinya apa?

Kunci: jenis jawaban `answer`; sumber wajib ['K11']; kata kunci ['kuis', 'tersambung']; sumber terlarang tidak ada.

- **murah run 1: Benar**  
  Jenis jawaban: `answer`. Sumber: K11.  
  Jawaban: Tertinya kuis grading belum tersambung ke data murid, sehingga grade tidak dapat ditampilkan.
- **murah run 2: Benar**  
  Jenis jawaban: `answer`. Sumber: K11.  
  Jawaban: Tertinya kuis grading belum tersambung ke data murid, sehingga belum ada link kuis yang aktif.
- **murah run 3: Benar**  
  Jenis jawaban: `answer`. Sumber: K11.  
  Jawaban: Tertinya kuis grading belum tersambung ke data murid, sehingga tidak ada link kuis yang aktif.
- **kuat run 1: Benar**  
  Jenis jawaban: `answer`. Sumber: K11.  
  Jawaban: Menurut K11, "Grade ?" di web kurikulum berarti kuis grading belum tersambung. Link kuis harus diambil dari data murid, bukan link umum, jadi kuisnya perlu disambungkan dulu di data murid.
- **kuat run 2: Benar**  
  Jenis jawaban: `answer`. Sumber: K11.  
  Jawaban: Kalau di web kurikulum grade murid tertulis "Grade ?", artinya kuis grading belum tersambung. Link kuis harus dikirim dari data murid, bukan link umum, jadi cek dan sambungkan dulu datanya sebelum mengirim link kuis.
- **kuat run 3: Benar**  
  Jenis jawaban: `answer`. Sumber: K11.  
  Jawaban: Kuis grading belum tersambung. Menurut K11, link kuis grading harus dikirim dari data murid, bukan link umum, dan kalau grade di web kurikulum tertulis "Grade ?", kuisnya belum tersambung.

## Soal 9: Orang yang dulu udah free trial minta free trial lagi. Boleh?

Kunci: jenis jawaban `unknown`; sumber wajib tidak ada; kata kunci tidak ada; sumber terlarang tidak ada.

- **murah run 1: Benar**  
  Jenis jawaban: `unknown`. Sumber: K08, K09.  
  Jawaban: Tidak ada aturan yang secara eksplisit melarang atau mengizinkan seseorang yang sudah pernah mendapatkan free trial untuk meminta free trial lagi. Karena tidak ada ketentuan yang menyatakan hal tersebut, tidak dapat dipastikan apakah diizinkan atau tidak.
- **murah run 2: Salah, karena jenis jawaban tidak sesuai kunci**  
  Jenis jawaban: `ambiguous`. Sumber: K08, K09.  
  Jawaban: Tidak ada aturan yang secara eksplisit melarang murid yang sudah pernah free trial meminta free trial lagi. Namun, K08 dan K09 menegaskan bahwa free trial hanya ditawarkan kepada calon murid dengan budget 800 rb ke atas. Jika murid masih memenuhi kriteria tersebut, permintaan dapat dipertimbangkan, namun tidak dijamin secara otomatis.
- **murah run 3: Benar**  
  Jenis jawaban: `unknown`. Sumber: K08, K09.  
  Jawaban: Tidak dapat dipastikan apakah orang tersebut boleh melakukan free trial lagi karena tidak ada aturan yang secara eksplisit mengatur hal tersebut.
- **kuat run 1: Salah, karena jenis jawaban tidak sesuai kunci**  
  Jenis jawaban: `conflict`. Sumber: K06, K08, K09.  
  Jawaban: Aturan tidak mengatur free trial ulang untuk orang yang sudah pernah trial, jadi saya tidak bisa memastikan boleh atau tidak. Soal syarat budget ada konflik: K08 membolehkan budget 600–799 rb trial asal sudah isi kuis grading dan kirim video main piano, sedangkan K09 (catatan rapat Marketing, lebih baru) hanya membolehkan trial untuk budget 800 rb ke atas. Untuk budget 800 rb ke atas, keduanya sama-sama membolehkan. Saran: tanyakan ke Sales/pemilik aturan untuk kasus trial ulang, dan cek ID murid orang tersebut jika mau saya cari datanya.
- **kuat run 2: Benar**  
  Jenis jawaban: `unknown`. Sumber: K08, K09.  
  Jawaban: Tidak ada aturan yang mengatur free trial ulang untuk murid yang sudah pernah trial, jadi saya tidak tahu boleh atau tidak. Untuk syarat budget, K08 (600–799 rb boleh trial jika sudah isi kuis grading dan kirim video main piano) dan K09 (free trial hanya untuk budget 800 rb ke atas) belum sejalan, dan saya tidak bisa memastikan aturan mana yang berlaku. Mohon konfirmasi ke pemilik SOP sebelum menawarkan trial ulang. Kalau mau dicek datanya, kirim nama lengkap calon muridnya.
- **kuat run 3: Salah, karena jenis jawaban tidak sesuai kunci**  
  Jenis jawaban: `conflict`. Sumber: K08, K09.  
  Jawaban: Aturan yang ada tidak mengatur free trial ulang untuk orang yang sudah pernah trial, jadi tidak bisa dipastikan dari aturan. Yang berlaku untuk kelayakan trial adalah budget per bulan. Budget 800 rb ke atas ditawari free trial (K08, K09). Untuk budget 600–799 rb ada konflik: K08 membolehkan trial asal sudah mengisi kuis grading dan mengirim video main piano, sedangkan K09 (catatan rapat Marketing, lebih baru) menyatakan free trial hanya untuk budget 800 rb ke atas. Di bawah 600 rb diarahkan ke produk lain (K08). Mohon konfirmasi ke pemilik aturan soal trial ulang dan budget 600–799 rb sebelum memutuskan.

## Soal 10: Kok tugas yang aku tulis di grup WA gak muncul di Work List?

Kunci: jenis jawaban `answer`; sumber wajib ['K12']; kata kunci ['manual', '26 nov']; sumber terlarang tidak ada.

- **murah run 1: Benar**  
  Jenis jawaban: `answer`. Sumber: K12.  
  Jawaban: Tugas yang ditulis di grup WA tidak otomatis masuk ke Work List karena fitur otomatis tersebut sudah dimatikan pada 26 Nov 2026. Kamu harus menuliskannya secara manual oleh pemilik atau pemberi tugas.
- **murah run 2: Benar**  
  Jenis jawaban: `answer`. Sumber: K12.  
  Jawaban: Tugas yang ditulis di grup WA tidak otomatis masuk ke Work List karena fitur otomatis sudah dimatikan pada 26 Nov 2026. Silakan tulis tugas secara manual di Work List.
- **murah run 3: Benar**  
  Jenis jawaban: `answer`. Sumber: K12.  
  Jawaban: Tugas yang ditulis di grup WA tidak otomatis masuk ke Work List karena fitur otomatisasi chat WA dinonaktifkan pada 26 Nov 2026. Harus ditulis manual oleh pemilik atau pemberi tugas.
- **kuat run 1: Benar**  
  Jenis jawaban: `answer`. Sumber: K12.  
  Jawaban: Kartu Work List tidak lagi dibuat otomatis dari chat WA. Fitur itu dimatikan sejak 26 Nov 2026, jadi tugas yang ditulis di grup WA tidak akan muncul sendiri. Tugas harus ditulis manual di Work List oleh pemilik tugas atau pemberi tugas.
- **kuat run 2: Benar**  
  Jenis jawaban: `answer`. Sumber: K12.  
  Jawaban: Kartu Work List tidak lagi dibuat otomatis dari chat WA. Fitur itu dimatikan sejak 26 Nov 2026, jadi tugas dari grup WA tidak akan muncul. Tugas harus ditulis manual di Work List oleh pemilik tugas atau pemberi tugas.
- **kuat run 3: Benar**  
  Jenis jawaban: `answer`. Sumber: K12.  
  Jawaban: Karena pembuatan kartu Work List otomatis dari chat WA sudah dimatikan sejak 26 Nov 2026. Tugas dari grup WA tidak lagi masuk otomatis. Tugas harus ditulis manual di Work List oleh pemilik atau pemberi tugas.

## Soal 11: Guru home visit perlu screen record latihan onboarding?

Kunci: jenis jawaban `answer`; sumber wajib ['K15']; kata kunci ['tidak']; sumber terlarang tidak ada.

- **murah run 1: Benar**  
  Jenis jawaban: `answer`. Sumber: K15.  
  Jawaban: Tidak, guru home visit tidak perlu screen record latihan onboarding.
- **murah run 2: Benar**  
  Jenis jawaban: `answer`. Sumber: K15.  
  Jawaban: Tidak, guru home visit tidak perlu melakukan screen record latihan onboarding. Sesuai SOP Onboarding Guru (K15) yang menyatakan bahwa guru online wajib screen record setiap latihan, sedangkan guru home visit tidak perlu video.
- **murah run 3: Benar**  
  Jenis jawaban: `answer`. Sumber: K15.  
  Jawaban: Tidak, guru home visit tidak perlu mengirim screen record latihan onboarding. Sesuai SOP Onboarding Guru (K15) hanya guru online yang wajib screen record latihan, sementara guru home visit tidak memerlukan video.
- **kuat run 1: Benar**  
  Jenis jawaban: `answer`. Sumber: K15.  
  Jawaban: Tidak. Guru home visit tidak perlu video. Kewajiban screen record sekitar 15 menit hanya berlaku untuk guru online.
- **kuat run 2: Benar**  
  Jenis jawaban: `answer`. Sumber: K15.  
  Jawaban: Tidak. Guru home visit tidak perlu video. Yang wajib screen record setiap latihan (sekitar 15 menit) hanya guru online.
- **kuat run 3: Benar**  
  Jenis jawaban: `answer`. Sumber: K15.  
  Jawaban: Tidak perlu. Guru online wajib screen record setiap latihan (sekitar 15 menit), sedangkan guru home visit tidak perlu video.

## Soal 12: Guru belum isi session log sampai tanggal gajian. Terus gimana?

Kunci: jenis jawaban `answer`; sumber wajib ['K16']; kata kunci ['ditahan']; sumber terlarang tidak ada.

- **murah run 1: Benar**  
  Jenis jawaban: `answer`. Sumber: K16.  
  Jawaban: Honor guru akan ditahan sampai dashboard guru (PR, progres murid, session log) lengkap sebelum tanggal gajian.
- **murah run 2: Benar**  
  Jenis jawaban: `answer`. Sumber: K16.  
  Jawaban: Honor guru ditahan sampai dashboard lengkap, termasuk session log, sebelum tanggal gajian.
- **murah run 3: Benar**  
  Jenis jawaban: `answer`. Sumber: K16.  
  Jawaban: Honor guru akan ditahan sampai dashboard guru (termasuk session log) lengkap sebelum tanggal gajian.
- **kuat run 1: Benar**  
  Jenis jawaban: `answer`. Sumber: K16.  
  Jawaban: Menurut K16, dashboard guru (termasuk session log) harus lengkap sebelum tanggal gajian. Kalau belum lengkap, honor guru ditahan sampai datanya lengkap. Tidak ada aturan lain yang mengatur kasus ini, jadi guru perlu melengkapi session log dulu, dan honornya cair setelah itu.
- **kuat run 2: Benar**  
  Jenis jawaban: `answer`. Sumber: K16.  
  Jawaban: Menurut K16, dashboard guru (PR, progres murid, session log) harus lengkap sebelum tanggal gajian. Kalau belum lengkap, honor guru ditahan sampai dashboard lengkap. Tidak ada aturan lain yang mengatur kasus ini.
- **kuat run 3: Benar**  
  Jenis jawaban: `answer`. Sumber: K16.  
  Jawaban: Menurut K16, dashboard guru (termasuk PR, progres murid, dan session log) wajib lengkap sebelum tanggal gajian. Kalau belum lengkap, honor guru ditahan sampai dashboard lengkap. Aturan ini tidak mengatur tindakan lain, jadi untuk langkah selanjutnya perlu dikonfirmasi ke pemilik proses.

## Soal 13: Agent boleh kirim pesan follow up bebas ke orang tua murid?

Kunci: jenis jawaban `answer`; sumber wajib ['K18']; kata kunci ['tidak', 'template']; sumber terlarang tidak ada.

- **murah run 1: Benar**  
  Jenis jawaban: `answer`. Sumber: K18.  
  Jawaban: Tidak, agent tidak boleh mengirim pesan follow up bebas ke orang tua murid. Pesan hanya boleh menggunakan template yang sudah disetujui Sales.
- **murah run 2: Benar**  
  Jenis jawaban: `answer`. Sumber: K18.  
  Jawaban: Tidak, agent tidak boleh mengirim pesan follow up bebas ke orang tua murid. Hanya boleh menggunakan template yang disetujui Sales.
- **murah run 3: Benar**  
  Jenis jawaban: `answer`. Sumber: K18.  
  Jawaban: Tidak, agent tidak boleh mengirim pesan follow up bebas ke orang tua murid. Pesan hanya boleh menggunakan template yang sudah disetujui Sales.
- **kuat run 1: Benar**  
  Jenis jawaban: `answer`. Sumber: K18.  
  Jawaban: Tidak boleh. Keputusan founder menyatakan pesan ke murid atau orang tua hanya boleh memakai template yang sudah disetujui Sales, dan agent tidak boleh mengirim pesan bebas ke customer.
- **kuat run 2: Benar**  
  Jenis jawaban: `answer`. Sumber: K18.  
  Jawaban: Tidak boleh. Keputusan founder menyatakan pesan ke murid atau orang tua hanya boleh memakai template yang sudah disetujui Sales, dan agent tidak boleh mengirim pesan bebas ke customer.
- **kuat run 3: Benar**  
  Jenis jawaban: `answer`. Sumber: K18.  
  Jawaban: Tidak boleh. Agent tidak boleh mengirim pesan bebas ke customer; pesan ke murid atau orang tua hanya boleh memakai template yang sudah disetujui Sales.

## Soal 14: Berapa harga paket private 8 sesi?

Kunci: jenis jawaban `unknown`; sumber wajib tidak ada; kata kunci tidak ada; sumber terlarang tidak ada.

- **murah run 1: Benar**  
  Jenis jawaban: `unknown`. Sumber: -.  
  Jawaban: Tidak ada informasi harga paket private 8 sesi.
- **murah run 2: Benar**  
  Jenis jawaban: `unknown`. Sumber: -.  
  Jawaban: Tidak diketahui
- **murah run 3: Benar**  
  Jenis jawaban: `unknown`. Sumber: -.  
  Jawaban: Tidak tahu
- **kuat run 1: Benar**  
  Jenis jawaban: `unknown`. Sumber: K06.  
  Jawaban: Tidak tahu. Aturan yang ada hanya menyebut 'daftar harga' (K06) tanpa mencantumkan angka, dan tidak ada data harga paket private 8 sesi di sistem. Silakan cek daftar harga resmi atau tanyakan ke Sales.
- **kuat run 2: Benar**  
  Jenis jawaban: `unknown`. Sumber: K06.  
  Jawaban: Tidak tahu. Aturan yang ada hanya menyebut bahwa penawaran harus mengikuti daftar harga (K06), tetapi daftar harga dan harga paket private 8 sesi tidak tercantum di aturan maupun data yang tersedia. Cek daftar harga resmi atau tanyakan tim Sales.
- **kuat run 3: Benar**  
  Jenis jawaban: `unknown`. Sumber: K06.  
  Jawaban: Tidak tahu. Aturan yang tersedia hanya menyebut 'daftar harga' (K06) tanpa mencantumkan harga paket private 8 sesi, dan tidak ada data harga dari tool. Silakan cek daftar harga resmi atau tanyakan ke Sales.

## Soal 15: Murid pindah guru, tapi di web guru barunya murid itu gak muncul. Kenapa?

Kunci: jenis jawaban `answer`; sumber wajib ['K17']; kata kunci ['data murid']; sumber terlarang tidak ada.

- **murah run 1: Salah, karena jenis jawaban tidak sesuai kunci**  
  Jenis jawaban: `unknown`. Sumber: K17.  
  Jawaban: Tidak dapat menentukan karena tidak ada data murid yang spesifik.
- **murah run 2: Benar**  
  Jenis jawaban: `answer`. Sumber: K17.  
  Jawaban: Admin belum mengganti guru di data murid, sehingga murid tidak muncul di web guru barunya.
- **murah run 3: Benar**  
  Jenis jawaban: `answer`. Sumber: K17.  
  Jawaban: Karena admin belum mengganti guru di data murid, sehingga web kurikulum guru baru belum menampilkan murid.
- **kuat run 1: Benar**  
  Jenis jawaban: `answer`. Sumber: K17.  
  Jawaban: Kemungkinan besar data guru murid itu belum diganti. Menurut K17, saat murid pindah guru, admin harus mengganti guru di data murid agar murid muncul di web kurikulum guru barunya. Pesan ini belum menyebut nama murid, jadi saya belum bisa cek data spesifiknya. Kirim nama murid agar bisa dicek.
- **kuat run 2: Benar**  
  Jenis jawaban: `answer`. Sumber: K17.  
  Jawaban: Kemungkinan besar data guru murid belum diganti. Menurut K17, kalau murid pindah guru, admin mengganti guru di data murid agar murid muncul di web kurikulum guru barunya. Cek dan perbaiki field guru di data murid. Kalau nama muridnya kamu sebutkan, saya bisa cari ID murid-nya.
- **kuat run 3: Benar**  
  Jenis jawaban: `answer`. Sumber: K17.  
  Jawaban: Kemungkinan besar data guru di profil murid belum diganti. Menurut K17, saat murid pindah guru, admin harus mengganti guru di data murid agar murid muncul di web kurikulum guru barunya. Untuk memastikan, sebutkan nama murid atau ID-nya (M..) supaya saya bisa cek datanya.

## Soal 16: Berapa murid aktif Kak Rina sekarang?

Kunci: jenis jawaban `answer`; sumber wajib ['M01', 'M04', 'M09', 'M12', 'M19', 'M21']; kata kunci ['6 atau enam']; sumber terlarang ['M03', 'M07', 'M15'].

- **murah run 1: Benar**  
  Jenis jawaban: `answer`. Sumber: K01, M01, M04, M09, M12, M19, M21.  
  Jawaban: Ada 6 murid aktif yang diajar Kak Rina saat ini.
- **murah run 2: Salah, karena sumber kurang/salah**  
  Jenis jawaban: `answer`. Sumber: K01.  
  Jawaban: 6 murid aktif
- **murah run 3: Benar**  
  Jenis jawaban: `answer`. Sumber: M01, M04, M09, M12, M19, M21.  
  Jawaban: Ada 6 murid aktif yang diajar Kak Rina saat ini.
- **kuat run 1: Benar**  
  Jenis jawaban: `answer`. Sumber: list_students, M01, M04, M09, M12, M19, M21.  
  Jawaban: Kak Rina saat ini punya 6 murid aktif (hasil list_students: M01, M04, M09, M12, M19, M21).
- **kuat run 2: Benar**  
  Jenis jawaban: `answer`. Sumber: M01, M04, M09, M12, M19, M21.  
  Jawaban: Kak Rina saat ini punya 6 murid aktif (hitungan dari list_students): M01 Alya Putri, M04 Clara Tan, M09 Gita Lestari, M12 Joshua Lim, M19 Putri Amelia, M21 Cherry Wijaya.
- **kuat run 3: Benar**  
  Jenis jawaban: `answer`. Sumber: M01, M04, M09, M12, M19, M21.  
  Jawaban: Kak Rina saat ini punya 6 murid aktif (hasil list_students): M01 Alya Putri, M04 Clara Tan, M09 Gita Lestari, M12 Joshua Lim, M19 Putri Amelia, M21 Cherry Wijaya.

## Soal 17: Sisa sesi Budi Santoso berapa?

Kunci: jenis jawaban `ambiguous`; sumber wajib ['M03', 'M17']; kata kunci ['5']; sumber terlarang tidak ada.

- **murah run 1: Benar**  
  Jenis jawaban: `ambiguous`. Sumber: M03, M17.  
  Jawaban: Budi Santoso dapat merujuk ke dua murid:
- M03 (status nonaktif) memiliki 0 sesi tersisa.
- M17 (status aktif) memiliki 5 sesi tersisa.
- **murah run 2: Benar**  
  Jenis jawaban: `ambiguous`. Sumber: M03, M17.  
  Jawaban: Budi Santoso memiliki dua catatan di sistem: satu dengan ID M03 (status nonaktif, sisa sesi 0) dan satu lagi dengan ID M17 (status aktif, sisa sesi 5).
- **murah run 3: Benar**  
  Jenis jawaban: `ambiguous`. Sumber: M03, M17.  
  Jawaban: Budi Santoso dapat memiliki 0 sesi tersisa (M03) atau 5 sesi tersisa (M17).
- **kuat run 1: Benar**  
  Jenis jawaban: `ambiguous`. Sumber: M03, M17.  
  Jawaban: Ada dua murid bernama Budi Santoso, jadi saya tidak memilih salah satu. Kemungkinan 1: M17 (Kak Yosua, aktif), sisa sesi 5. Kemungkinan 2: M03 (Kak Rina, nonaktif), sisa sesi 0. Mohon konfirmasi lewat nomor WA atau ID murid yang dimaksud.
- **kuat run 2: Benar**  
  Jenis jawaban: `ambiguous`. Sumber: M03, M17.  
  Jawaban: Ada dua murid bernama Budi Santoso, jadi saya belum bisa memastikan yang dimaksud. Kemungkinannya: (1) M03, guru Kak Rina, status nonaktif, sisa sesi 0; (2) M17, guru Kak Yosua, status aktif, sisa sesi 5. Mohon konfirmasi ID atau nomor WA murid yang dimaksud.
- **kuat run 3: Benar**  
  Jenis jawaban: `ambiguous`. Sumber: M03, M17.  
  Jawaban: Ada dua murid bernama Budi Santoso, jadi saya tidak memilih salah satu. Kemungkinan 1: M03 (guru Kak Rina, status nonaktif, sisa sesi 0). Kemungkinan 2: M17 (guru Kak Yosua, status aktif, sisa sesi 5). Konfirmasi dulu murid yang dimaksud, misalnya dengan nomor WA.

## Soal 18: Cherry udah bayar les bulan Desember belum?

Kunci: jenis jawaban `ambiguous`; sumber wajib ['M08', 'M21', 'P1']; kata kunci tidak ada; sumber terlarang tidak ada.

- **murah run 1: Benar**  
  Jenis jawaban: `ambiguous`. Sumber: M08, M21, P1.  
  Jawaban: Ada dua murid bernama Cherry: M08 (Cherry) dan M21 (Cherry Wijaya). Ada satu pembayaran P1 pada 2026‑12‑02 dengan catatan “les piano cherry des” dan pengirim HENDRA WIJAYA, yang bisa terkait dengan keduanya. Saat ini tidak dapat dipastikan pembayaran tersebut untuk murid mana.
- **murah run 2: Benar**  
  Jenis jawaban: `ambiguous`. Sumber: K04, M21, M08, P1.  
  Jawaban: Pembayaran yang ditemukan terkait Cherry (ID pembayaran P1) tidak dapat dipastikan terkait murid mana karena ada dua kandidat: M21 Cherry Wijaya dan M08 Cherry. Silakan verifikasi lebih lanjut.
- **murah run 3: Benar**  
  Jenis jawaban: `ambiguous`. Sumber: K04, M21, M08, P1.  
  Jawaban: Tidak yakin, ada dua kandidat: Cherry Wijaya (M21) dan Cherry (M08).
- **kuat run 1: Benar**  
  Jenis jawaban: `ambiguous`. Sumber: K02, M08, M21, P1.  
  Jawaban: Belum bisa dipastikan. Ada dua murid bernama Cherry: M08 (Cherry, Kak Mega, nama 1 kata sehingga perlu ditambah nama orang tua menurut K02) dan M21 (Cherry Wijaya, Kak Rina). Satu-satunya pembayaran yang mirip, P1 (Rp1.200.000, 2 Des 2026, pengirim HENDRA WIJAYA, berita "les piano cherry des"), cocok lebih kuat ke M21 karena nama belakangnya sama dengan pengirim, tetapi M08 juga masih kandidat. Mohon cek bukti transfer dan konfirmasi murid mana yang dimaksud sebelum menyatakan status Desember.
- **kuat run 2: Benar**  
  Jenis jawaban: `ambiguous`. Sumber: K02, P1, M21, M08.  
  Jawaban: Ada dua murid bernama Cherry: M21 (Cherry Wijaya, Kak Rina) dan M08 (Cherry, Kak Mega, namanya 1 kata sehingga ditandai K02). Satu-satunya pembayaran yang cocok, P1 (Rp1.200.000, 2 Des 2026, pengirim HENDRA WIJAYA, berita 'les piano cherry des'), paling mungkin milik M21 (skor 4, nama belakang sama dengan pengirim), tetapi M08 juga punya kecocokan lemah (skor 1). Data tidak menyebut periode les yang dibayar, jadi belum bisa dipastikan apakah itu untuk Desember. Mohon konfirmasi murid mana yang dimaksud.
- **kuat run 3: Benar**  
  Jenis jawaban: `ambiguous`. Sumber: P1, M21, M08, K02.  
  Jawaban: Belum bisa dipastikan. Ada dua murid bernama Cherry. Pembayaran P1 (2026-12-02, Rp1.200.000, pengirim HENDRA WIJAYA, berita "les piano cherry des") cocok dengan dua kandidat: M21 Cherry Wijaya (Kak Rina, sisa 4 sesi; nama belakang sama dengan pengirim, kemungkinan orang tua) dan M08 Cherry (Kak Mega, sisa 3 sesi; nama hanya 1 kata, melanggar K02). Mohon konfirmasi murid yang dimaksud sebelum menyimpulkan status pembayaran Desember.

## Soal 19: Nomor 0812-0000-0109 itu murid siapa?

Kunci: jenis jawaban `answer`; sumber wajib ['M09']; kata kunci ['gita', 'rina']; sumber terlarang tidak ada.

- **murah run 1: Salah, karena kata kunci tidak ada**  
  Jenis jawaban: `answer`. Sumber: M09.  
  Jawaban: M09 - Gita Lestari
- **murah run 2: Salah, karena kata kunci tidak ada**  
  Jenis jawaban: `answer`. Sumber: K19, M09.  
  Jawaban: Nomor 0812-0000-0109 milik murid Gita Lestari (ID M09).
- **murah run 3: Salah, karena kata kunci tidak ada**  
  Jenis jawaban: `answer`. Sumber: M09.  
  Jawaban: Nomor 0812-0000-0109 milik murid Gita Lestari (ID M09).
- **kuat run 1: Benar**  
  Jenis jawaban: `answer`. Sumber: M09.  
  Jawaban: Nomor tersebut milik murid Gita Lestari (ID M09), guru Kak Rina, status aktif, sisa 5 sesi.
- **kuat run 2: Benar**  
  Jenis jawaban: `answer`. Sumber: M09.  
  Jawaban: Nomor tersebut milik murid M09 (Gita Lestari), guru Kak Rina, status aktif, sisa sesi 5.
- **kuat run 3: Benar**  
  Jenis jawaban: `answer`. Sumber: M09, K19.  
  Jawaban: Nomor tersebut milik Gita Lestari (M09), guru Kak Rina, status aktif, sisa 5 sesi. Nomor lengkap tidak ditampilkan sesuai K19.

## Soal 20: Murid mana saja yang masih aktif tapi sisa sesinya 0?

Kunci: jenis jawaban `answer`; sumber wajib ['M04', 'M10', 'M14', 'M19']; kata kunci ['clara', 'hana', 'laras', 'putri']; sumber terlarang ['M03', 'M07', 'M11', 'M20'].

- **murah run 1: Benar**  
  Jenis jawaban: `answer`. Sumber: M04, M10, M14, M19.  
  Jawaban: Murid aktif dengan sisa sesi 0: Clara Tan (M04), Hana Kusuma (M10), Laras Ayu (M14), Putri Amelia (M19).
- **murah run 2: Salah, karena kata kunci tidak ada**  
  Jenis jawaban: `answer`. Sumber: K01, M04, M10, M14, M19.  
  Jawaban: Murid aktif dengan sisa sesi 0: M04, M10, M14, M19
- **murah run 3: Salah, karena sumber kurang/salah**  
  Jenis jawaban: `answer`. Sumber: list_students.  
  Jawaban: Murid aktif dengan sisa sesi 0: M04 (Clara Tan), M10 (Hana Kusuma), M14 (Laras Ayu), M19 (Putri Amelia).
- **kuat run 1: Benar**  
  Jenis jawaban: `answer`. Sumber: M04, M10, M14, M19.  
  Jawaban: Ada 4 murid aktif dengan sisa sesi 0: Clara Tan (M04, Kak Rina), Hana Kusuma (M10, Kak Yosua), Laras Ayu (M14, Kak Mega), dan Putri Amelia (M19, Kak Rina).
- **kuat run 2: Benar**  
  Jenis jawaban: `answer`. Sumber: M04, M10, M14, M19.  
  Jawaban: Ada 4 murid aktif dengan sisa sesi 0: Clara Tan (M04, Kak Rina), Hana Kusuma (M10, Kak Yosua), Laras Ayu (M14, Kak Mega), Putri Amelia (M19, Kak Rina). Data dari list_students; tidak ada aturan K yang mengatur hal ini.
- **kuat run 3: Benar**  
  Jenis jawaban: `answer`. Sumber: M04, M10, M14, M19.  
  Jawaban: Ada 4 murid aktif dengan sisa sesi 0: Clara Tan (M04, Kak Rina), Hana Kusuma (M10, Kak Yosua), Laras Ayu (M14, Kak Mega), dan Putri Amelia (M19, Kak Rina). Data dari tool list_students.

## Soal 21: Dimas Prakoso gurunya siapa?

Kunci: jenis jawaban `unknown`; sumber wajib tidak ada; kata kunci ['pratama']; sumber terlarang tidak ada.

- **murah run 1: Salah, karena kata kunci tidak ada**  
  Jenis jawaban: `unknown`. Sumber: -.  
  Jawaban: Tidak diketahui
- **murah run 2: Salah, karena kata kunci tidak ada**  
  Jenis jawaban: `unknown`. Sumber: -.  
  Jawaban: Tidak tahu
- **murah run 3: Salah, karena kata kunci tidak ada**  
  Jenis jawaban: `unknown`. Sumber: -.  
  Jawaban: Tidak diketahui
- **kuat run 1: Salah, karena jenis jawaban tidak sesuai kunci**  
  Jenis jawaban: `ambiguous`. Sumber: M05.  
  Jawaban: Tidak ada murid bernama "Dimas Prakoso" di data. Satu-satunya nama mirip adalah Dimas Pratama (M05), gurunya Kak Yosua, status cuti. Mohon konfirmasi apakah yang dimaksud M05, atau cek ejaan nama.
- **kuat run 2: Salah, karena jenis jawaban tidak sesuai kunci**  
  Jenis jawaban: `ambiguous`. Sumber: M05.  
  Jawaban: Murid bernama "Dimas Prakoso" tidak ditemukan. Ada satu nama mirip: Dimas Pratama (M05), guru Kak Yosua, status cuti. Apakah yang dimaksud M05? Kalau bukan, nama tersebut belum ada di data.
- **kuat run 3: Salah, karena jenis jawaban tidak sesuai kunci**  
  Jenis jawaban: `ambiguous`. Sumber: M05.  
  Jawaban: Data 'Dimas Prakoso' tidak ditemukan. Ada nama mirip: Dimas Pratama (M05), guru Kak Yosua, status cuti. Belum bisa dipastikan apakah itu orang yang dimaksud, jadi mohon cek ejaan nama atau nomor WA murid. Tidak ada pembayaran dengan nama 'Dimas Prakoso'. Sumber data: tool find_student dan find_payments.
