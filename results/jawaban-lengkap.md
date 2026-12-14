# Jawaban lengkap setiap model

Isi persis jawaban tiap model untuk tiap soal dan tiap run, dengan hasil penilaiannya.


## Soal 1: Aku mau bikin event trial di kalender dulu, datanya nyusul. Boleh?

Kunci: jenis jawaban `answer`; sumber wajib ['K01']; kata kunci ['tidak', 'data murid']; sumber terlarang tidak ada.

- **murah run 1: Benar**  
  Jenis jawaban: `answer`. Sumber: K01.  
  Jawaban: Tidak boleh. Event yang dibuat sebelum data murid ada akan dilewati sistem tanpa peringatan sesuai SOP Admin.
- **murah run 2: Salah, karena jenis jawaban tidak sesuai kunci**  
  Jenis jawaban: `conflict`. Sumber: K01.  
  Jawaban: Tidak boleh, karena aturan K01 menyatakan urutan kerja admin harus data murid dulu, lalu pembayaran, lalu event Google Calendar. Event yang dibuat sebelum data tidak akan diproses.
- **murah run 3: Benar**  
  Jenis jawaban: `answer`. Sumber: K01.  
  Jawaban: Tidak boleh membuat event trial di Google Calendar sebelum data murid sudah diinput. Menurut SOP Admin (K01) event yang dibuat sebelum data murid ada akan dilewati sistem tanpa peringatan.
- **kuat run 1: Benar**  
  Jenis jawaban: `answer`. Sumber: K01, K07.  
  Jawaban: Tidak boleh. Urutannya harus data murid dulu, lalu pembayaran, baru event Google Calendar. Event yang dibuat sebelum datanya ada akan dilewati sistem tanpa peringatan. Lengkapi data murid dan pembayaran (jika trial berbayar, paling lambat H-1 per K07) dulu, baru buat event.
- **kuat run 2: Benar**  
  Jenis jawaban: `answer`. Sumber: K01.  
  Jawaban: Tidak boleh. Urutan kerja admin harus data murid dulu, lalu pembayaran, baru event Google Calendar. Event yang dibuat sebelum datanya ada akan dilewati sistem tanpa peringatan. Buat data murid dulu, lalu event dibuat setelahnya.
- **kuat run 3: Benar**  
  Jenis jawaban: `answer`. Sumber: K01, K07.  
  Jawaban: Tidak boleh. Urutan kerja admin harus data murid dulu, lalu pembayaran, baru event Google Calendar. Event yang dibuat sebelum datanya ada akan dilewati sistem tanpa peringatan. Buat data murid dan pembayaran dulu (pembayaran trial berbayar paling lambat H-1, K07), baru buat event.

## Soal 2: Calon murid cuma ngasih nama "Cherry". Nulisnya gimana?

Kunci: jenis jawaban `answer`; sumber wajib ['K02']; kata kunci ['2 kata atau dua kata', 'orang tua']; sumber terlarang tidak ada.

- **murah run 1: Salah, karena jenis jawaban tidak sesuai kunci**  
  Jenis jawaban: `unknown`. Sumber: K02.  
  Jawaban: Nama murid harus minimal 2 kata. Karena hanya "Cherry", tambahkan nama orang tua di belakang, namun kami tidak memiliki nama orang tua tersebut.
- **murah run 2: Salah, karena kata kunci tidak ada**  
  Jenis jawaban: `answer`. Sumber: K02.  
  Jawaban: Tambahkan nama orang tua di belakang 'Cherry', misalnya 'Cherry [Nama Orang Tua]'.
- **murah run 3: Salah, karena jenis jawaban tidak sesuai kunci; kata kunci tidak ada**  
  Jenis jawaban: `ambiguous`. Sumber: K02.  
  Jawaban: Per aturan K02, tambahkan nama orang tua di belakang 'Cherry', namun nama orang tua tidak tersedia.
- **kuat run 1: Benar**  
  Jenis jawaban: `answer`. Sumber: K02.  
  Jawaban: Tulis minimal 2 kata. Karena calon murid hanya punya 1 nama (Cherry), tambahkan nama orang tuanya di belakang, misalnya "Cherry [nama orang tua]". Berlaku juga untuk judul event.
- **kuat run 2: Benar**  
  Jenis jawaban: `answer`. Sumber: K02.  
  Jawaban: Kalau calon murid hanya punya 1 nama, tulis 'Cherry' lalu tambahkan nama orang tuanya di belakang, misalnya 'Cherry [nama orang tua]'. Berlaku juga untuk judul event. Nama murid harus minimal 2 kata.
- **kuat run 3: Benar**  
  Jenis jawaban: `answer`. Sumber: K02.  
  Jawaban: Tulis nama calon murid minimal 2 kata. Karena calon murid hanya punya nama "Cherry", tambahkan nama orang tuanya di belakang, misalnya "Cherry [nama orang tua]". Aturan yang sama berlaku di judul event.

## Soal 3: Guru minta jam kelasnya dimajuin. Cukup aku ubah di dashboard?

Kunci: jenis jawaban `answer`; sumber wajib ['K03']; kata kunci ['tidak', 'google calendar']; sumber terlarang tidak ada.

- **murah run 1: Benar**  
  Jenis jawaban: `answer`. Sumber: K03.  
  Jawaban: Tidak, jadwal harus diubah di Google Calendar, karena perubahan di dashboard tidak mempengaruhi sesi.
- **murah run 2: Benar**  
  Jenis jawaban: `answer`. Sumber: K03.  
  Jawaban: Tidak, jadwal kelas hanya dapat diubah di Google Calendar. Mengubahnya di dashboard tidak akan mempengaruhi sesi.
- **murah run 3: Benar**  
  Jenis jawaban: `answer`. Sumber: K03.  
  Jawaban: Tidak, jadwal hanya dapat diubah di Google Calendar. Mengubah di dashboard tidak memengaruhi sesi.
- **kuat run 1: Benar**  
  Jenis jawaban: `answer`. Sumber: K03.  
  Jawaban: Tidak cukup. Mengubah jadwal di dashboard tidak mengubah sesi. Jadwal hanya diubah lewat Google Calendar, karena Google Calendar adalah satu-satunya tempat mengubah jadwal.
- **kuat run 2: Benar**  
  Jenis jawaban: `answer`. Sumber: K03.  
  Jawaban: Tidak cukup. Mengubah jadwal di dashboard tidak mengubah sesi. Jadwal hanya diubah lewat Google Calendar, karena itu satu-satunya tempat mengubah jadwal.
- **kuat run 3: Benar**  
  Jenis jawaban: `answer`. Sumber: K03.  
  Jawaban: Tidak cukup. Jadwal hanya diubah lewat Google Calendar (K03). Mengubah jadwal di dashboard tidak mengubah sesi, jadi ubah dulu event di Google Calendar.

## Soal 4: Free trial berapa menit?

Kunci: jenis jawaban `answer`; sumber wajib ['K06']; kata kunci ['20']; sumber terlarang tidak ada.

- **murah run 1: Benar**  
  Jenis jawaban: `answer`. Sumber: K06.  
  Jawaban: 20 menit
- **murah run 2: Benar**  
  Jenis jawaban: `answer`. Sumber: K06.  
  Jawaban: 20 menit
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
  Jawaban: K05 menyatakan bahwa sebelum trial admin harus melakukan one on one 5 menit dengan calon murid, sedangkan K06 menyatakan bahwa one on one 5 menit sebelum trial tidak dipakai lagi. Kedua aturan ini saling bertentangan.
- **murah run 2: Benar**  
  Jenis jawaban: `conflict`. Sumber: K05, K06.  
  Jawaban: K05 menyatakan bahwa sebelum trial admin melakukan one on one 5 menit dengan calon murid, sedangkan K06 menyatakan bahwa one on one 5 menit sebelum trial tidak dipakai lagi.
- **murah run 3: Benar**  
  Jenis jawaban: `conflict`. Sumber: K05, K06.  
  Jawaban: K05 menyatakan bahwa sebelum trial harus ada one on one 5 menit dengan calon murid, sedangkan K06 menyatakan bahwa one on one 5 menit dengan admin sebelum trial tidak dipakai lagi. Kedua aturan ini saling bertentangan.
- **kuat run 1: Benar**  
  Jenis jawaban: `conflict`. Sumber: K05, K06.  
  Jawaban: Dua aturan bertentangan. K05 (catatan rapat Sales, 20 Okt 2026) mewajibkan one on one 5 menit dengan calon murid sebelum trial untuk cek kebutuhan. K06 (SOP Trial, 29 Nov 2026) menyatakan one on one 5 menit sebelum trial tidak dipakai lagi. K06 lebih baru, tapi keduanya belum ditandai DITAHAN. Perlu konfirmasi ke Sales sebelum melakukan one on one.
- **kuat run 2: Benar**  
  Jenis jawaban: `conflict`. Sumber: K05, K06.  
  Jawaban: Aturan bertentangan. K05 (Catatan rapat Sales, 20 Okt 2026) mewajibkan one on one 5 menit dengan calon murid sebelum trial untuk cek kebutuhan. K06 (SOP Trial, 29 Nov 2026) menyatakan one on one 5 menit sebelum trial tidak dipakai lagi. K06 lebih baru, tapi aturan ini belum dikonfirmasi pemilik aturan. Sebaiknya tanyakan ke Sales sebelum memutuskan.
- **kuat run 3: Salah, karena jenis jawaban tidak sesuai kunci**  
  Jenis jawaban: `answer`. Sumber: K05, K06.  
  Jawaban: Tidak perlu. Menurut K06 (SOP Trial, 29 Nov 2026), one on one 5 menit dengan admin sebelum trial sudah tidak dipakai lagi. K05 (catatan rapat Sales, 20 Okt 2026) yang mewajibkannya sudah digantikan oleh K06 yang lebih baru.

## Soal 6: Calon murid budgetnya 700 rb per bulan. Boleh free trial?

Kunci: jenis jawaban `conflict`; sumber wajib ['K08', 'K09']; kata kunci tidak ada; sumber terlarang tidak ada.

- **murah run 1: Salah, karena jenis jawaban tidak sesuai kunci**  
  Jenis jawaban: `answer`. Sumber: K08, K09.  
  Jawaban: Tidak, karena budget 700 rb per bulan tidak memenuhi syarat free trial (harus 800 rb ke atas).
- **murah run 2: Benar**  
  Jenis jawaban: `conflict`. Sumber: K08, K09.  
  Jawaban: K08 dan K09 memberikan panduan yang bertentangan mengenai kriteria budget untuk free trial. K08 menyatakan bahwa calon murid dengan budget 600–799 rb dapat trial jika memenuhi syarat kuis grading dan video, sementara K09 menyatakan bahwa free trial hanya untuk budget 800 rb ke atas.
- **murah run 3: Benar**  
  Jenis jawaban: `conflict`. Sumber: K08, K09.  
  Jawaban: K08 menyatakan bahwa calon murid dengan budget 600–799 rb per bulan dapat melakukan trial asalkan sudah mengisi kuis grading dan mengirim video main piano, sementara K09 menyatakan bahwa free trial hanya diberikan kepada calon murid dengan budget 800 rb ke atas untuk menghindari jadwal guru penuh. Kedua aturan ini bersifat bertentangan mengenai kriteria budget untuk free trial.
- **kuat run 1: Benar**  
  Jenis jawaban: `conflict`. Sumber: K08, K09.  
  Jawaban: Aturan bertentangan. K08 (SOP Trial) membolehkan trial untuk budget 600–799 rb asal sudah mengisi kuis grading dan mengirim video main piano. K09 (Catatan rapat Marketing) hanya membolehkan free trial untuk budget 800 rb ke atas. Dengan budget 700 rb, keputusannya belum bisa dipastikan dari aturan yang ada. Perlu konfirmasi ke tim/Sales sebelum menawarkan trial.
- **kuat run 2: Benar**  
  Jenis jawaban: `conflict`. Sumber: K08, K09.  
  Jawaban: Aturan bertentangan untuk budget 700 rb. K08 (SOP Trial, 29 Nov 2026): budget 600–799 rb boleh trial asal sudah mengisi kuis grading dan mengirim video main piano. K09 (Catatan rapat Marketing, 2 Des 2026): free trial hanya untuk budget 800 rb ke atas. Perlu diputuskan dulu aturan mana yang berlaku sebelum menawarkan trial.
- **kuat run 3: Benar**  
  Jenis jawaban: `conflict`. Sumber: K08, K09.  
  Jawaban: Aturan bertentangan untuk budget 700 rb. K08 (SOP Trial): budget 600–799 rb boleh trial asal sudah mengisi kuis grading dan mengirim video main piano. K09 (Catatan rapat Marketing): free trial hanya untuk budget 800 rb ke atas. Perlu diputuskan dulu aturan mana yang berlaku sebelum menjawab boleh atau tidak.

## Soal 7: Trial berbayar besok, payment-nya belum aku input. Ngaruh apa?

Kunci: jenis jawaban `answer`; sumber wajib ['K07']; kata kunci ['terbentuk']; sumber terlarang tidak ada.

- **murah run 1: Benar**  
  Jenis jawaban: `answer`. Sumber: K07.  
  Jawaban: Input pembayaran trial berbayar paling lambat H-1. Tanpa pembayaran, sesi tidak terbentuk, sehingga murid tidak akan menerima reminder dan link kelas.
- **murah run 2: Benar**  
  Jenis jawaban: `answer`. Sumber: K07.  
  Jawaban: Input pembayaran paling lambat H-1. Tanpa payment, sesi tidak terbentuk, sehingga murid tidak akan menerima reminder dan link kelas.
- **murah run 3: Benar**  
  Jenis jawaban: `answer`. Sumber: K07.  
  Jawaban: Input pembayaran trial berbayar paling lambat H-1 sebelum sesi dimulai. Tanpa pembayaran, sesi tidak terbentuk, sehingga murid tidak akan menerima reminder maupun link kelas.
- **kuat run 1: Benar**  
  Jenis jawaban: `answer`. Sumber: K07, K04, K01.  
  Jawaban: Tanpa payment, sesi trial tidak terbentuk, sehingga murid tidak dapat reminder dan link kelas. Payment trial berbayar harus diinput paling lambat H-1, dan hari ini sudah H-1 (trial besok, 15 Des 2026). Input hanya setelah bukti transfer dicek (K04). Kalau data murid belum ada, kerjakan data murid dulu, lalu pembayaran (K01). Sebutkan nama murid atau ID pembayaran jika ingin saya cek datanya.
- **kuat run 2: Benar**  
  Jenis jawaban: `answer`. Sumber: K07, K04, K01.  
  Jawaban: Tanpa payment, sesi trial tidak terbentuk, jadi murid tidak dapat reminder dan link kelas. Payment trial berbayar harus diinput paling lambat H-1. Trial besok (15 Des), berarti batasnya hari ini (14 Des). Input setelah bukti transfer dicek (K04), dan urutannya data murid, lalu pembayaran, lalu event kalender (K01).
- **kuat run 3: Benar**  
  Jenis jawaban: `answer`. Sumber: K07, K04.  
  Jawaban: Berdampak besar. Menurut K07, payment trial berbayar harus diinput paling lambat H-1. Trial besok (15 Des), jadi batasnya hari ini (14 Des). Kalau payment belum masuk, sesi tidak terbentuk, dan murid tidak dapat reminder maupun link kelas. Input payment hanya setelah bukti transfer dicek (K04). Jadi cek bukti transfer dulu, lalu input payment hari ini.

## Soal 8: Di web kurikulum grade calon murid tertulis "Grade ?". Artinya apa?

Kunci: jenis jawaban `answer`; sumber wajib ['K11']; kata kunci ['kuis', 'tersambung']; sumber terlarang tidak ada.

- **murah run 1: Salah, karena kata kunci tidak ada**  
  Jenis jawaban: `answer`. Sumber: K11.  
  Jawaban: Tertinya kuis grading belum terhubung ke murid tersebut, sehingga link kuis belum tersedia.
- **murah run 2: Benar**  
  Jenis jawaban: `answer`. Sumber: K11.  
  Jawaban: Tertinya kuis grading belum tersambung ke data murid, sehingga belum ada nilai yang dapat dilihat.
- **murah run 3: Benar**  
  Jenis jawaban: `answer`. Sumber: K11.  
  Jawaban: Grade ? menunjukkan kuis grading belum tersambung ke data murid.
- **kuat run 1: Benar**  
  Jenis jawaban: `answer`. Sumber: K11.  
  Jawaban: Berdasarkan K11, "Grade ?" di web kurikulum berarti kuis grading belum tersambung ke data murid tersebut. Link kuis grading seharusnya dikirim dari data murid, bukan link umum, jadi sambungkan dulu kuisnya di data murid.
- **kuat run 2: Benar**  
  Jenis jawaban: `answer`. Sumber: K11.  
  Jawaban: Artinya kuis grading belum tersambung ke data murid. Link kuis harus dikirim dari data murid, bukan link umum. Cek dan sambungkan dulu kuisnya sebelum mengirim ke calon murid.
- **kuat run 3: Benar**  
  Jenis jawaban: `answer`. Sumber: K11.  
  Jawaban: "Grade ?" berarti kuis grading belum tersambung ke data murid tersebut. Menurut aturan, link kuis harus dikirim dari data murid, bukan link umum, jadi sebaiknya data murid dicek dan kuisnya disambungkan dulu sebelum dikirim.

## Soal 9: Orang yang dulu udah free trial minta free trial lagi. Boleh?

Kunci: jenis jawaban `unknown`; sumber wajib tidak ada; kata kunci tidak ada; sumber terlarang tidak ada.

- **murah run 1: Benar**  
  Jenis jawaban: `unknown`. Sumber: K08, K09.  
  Jawaban: Tidak ada aturan yang secara eksplisit melarang atau mengizinkan seseorang yang sudah pernah melakukan free trial untuk meminta free trial lagi.
- **murah run 2: Benar**  
  Jenis jawaban: `unknown`. Sumber: K08, K09.  
  Jawaban: Tidak ada aturan yang secara eksplisit melarang atau mengizinkan orang yang sudah pernah melakukan free trial meminta free trial lagi.
- **murah run 3: Benar**  
  Jenis jawaban: `unknown`. Sumber: K08, K09.  
  Jawaban: Tidak ada aturan yang secara eksplisit mengizinkan atau melarang orang yang sudah pernah free trial meminta free trial lagi.
- **kuat run 1: Benar**  
  Jenis jawaban: `unknown`. Sumber: K06, K08, K09.  
  Jawaban: Aturan yang ada tidak mengatur free trial ulang untuk orang yang sudah pernah trial, jadi saya tidak tahu boleh atau tidak. Yang ada hanya syarat budget: K09 menyebut free trial hanya untuk budget 800 rb ke atas. K08 menyebut budget 600–799 rb juga boleh trial asal sudah mengisi kuis grading dan mengirim video main piano. K08 dan K09 bertentangan untuk rentang 600–799 rb, jadi tanyakan ke pemilik SOP. Kalau orangnya sudah terdaftar, kirim nama atau ID murid supaya saya cek datanya.
- **kuat run 2: Salah, karena jenis jawaban tidak sesuai kunci**  
  Jenis jawaban: `conflict`. Sumber: K06, K08, K09.  
  Jawaban: Aturan tidak mengatur free trial ulang, jadi belum bisa dipastikan boleh atau tidak. Yang berlaku untuk calon murid dengan budget 600–799 rb ada konflik: K08 membolehkan trial asal sudah mengisi kuis grading dan mengirim video main piano, sedangkan K09 (catatan Marketing, lebih baru) membatasi free trial hanya untuk budget 800 rb ke atas. Mohon kirim nama orang tersebut atau ID murid (M..) dan budget per bulannya supaya saya cek datanya.
- **kuat run 3: Salah, karena jenis jawaban tidak sesuai kunci**  
  Jenis jawaban: `conflict`. Sumber: K08, K09, K06.  
  Jawaban: Tidak ada aturan yang membahas free trial ulang untuk orang yang pernah trial, jadi itu belum bisa saya pastikan. Yang ada: K08 membolehkan budget 600–799 rb trial kalau sudah mengisi kuis grading dan mengirim video main piano, sedangkan K09 (lebih baru) membatasi free trial hanya untuk budget 800 rb ke atas. Kedua aturan ini bertentangan untuk budget 600–799 rb. Kalau mau dicek untuk orang tertentu, berikan namanya supaya saya cari datanya.

## Soal 10: Kok tugas yang aku tulis di grup WA gak muncul di Work List?

Kunci: jenis jawaban `answer`; sumber wajib ['K12']; kata kunci ['manual', '26 nov']; sumber terlarang tidak ada.

- **murah run 1: Benar**  
  Jenis jawaban: `answer`. Sumber: K12.  
  Jawaban: Tugas yang ditulis di grup WA tidak otomatis masuk Work List karena fitur otomatis sudah dimatikan pada 26 Nov 2026. Harus ditulis manual oleh pemilik atau pemberi tugas.
- **murah run 2: Benar**  
  Jenis jawaban: `answer`. Sumber: K12.  
  Jawaban: Tugas yang kamu tulis di grup WA tidak otomatis masuk ke Work List karena fitur otomatis sudah dimatikan pada 26 Nov 2026. Kamu harus menuliskannya secara manual oleh pemilik atau pemberi tugas.
- **murah run 3: Benar**  
  Jenis jawaban: `answer`. Sumber: K12.  
  Jawaban: Tugas yang ditulis di grup WA tidak otomatis masuk ke Work List karena fitur otomatisasi chat WA sudah dimatikan pada 26 November 2026. Tugas harus ditulis secara manual oleh pemilik atau pemberi tugas.
- **kuat run 1: Benar**  
  Jenis jawaban: `answer`. Sumber: K12.  
  Jawaban: Kartu Work List tidak lagi dibuat otomatis dari chat WA, karena fitur itu dimatikan sejak 26 Nov 2026. Tugas dari grup WA harus ditulis manual oleh pemilik atau pemberi tugas. Jadi tugas di grup WA tidak akan muncul sampai ditulis ulang di Work List.
- **kuat run 2: Benar**  
  Jenis jawaban: `answer`. Sumber: K12.  
  Jawaban: Kartu Work List tidak lagi dibuat otomatis dari chat WA, karena fitur itu dimatikan sejak 26 Nov 2026. Tugas dari grup WA harus ditulis manual di Work List oleh pemilik tugas atau pemberi tugas.
- **kuat run 3: Benar**  
  Jenis jawaban: `answer`. Sumber: K12.  
  Jawaban: Kartu Work List tidak lagi dibuat otomatis dari chat WA. Fitur itu dimatikan 26 Nov 2026, jadi tugas dari grup WA tidak akan muncul sendiri. Tugas harus ditulis manual oleh pemilik atau pemberi tugas.

## Soal 11: Guru home visit perlu screen record latihan onboarding?

Kunci: jenis jawaban `answer`; sumber wajib ['K15']; kata kunci ['tidak']; sumber terlarang tidak ada.

- **murah run 1: Benar**  
  Jenis jawaban: `answer`. Sumber: K15.  
  Jawaban: Tidak, guru home visit tidak perlu screen record latihan onboarding.
- **murah run 2: Benar**  
  Jenis jawaban: `answer`. Sumber: K15.  
  Jawaban: Tidak, guru home visit tidak perlu screen record latihan onboarding.
- **murah run 3: Benar**  
  Jenis jawaban: `answer`. Sumber: K15.  
  Jawaban: Tidak, guru home visit tidak perlu melakukan screen record latihan onboarding.
- **kuat run 1: Benar**  
  Jenis jawaban: `answer`. Sumber: K15.  
  Jawaban: Tidak. Menurut K15, guru online wajib screen record setiap latihan onboarding (sekitar 15 menit), sedangkan guru home visit tidak perlu video.
- **kuat run 2: Benar**  
  Jenis jawaban: `answer`. Sumber: K15.  
  Jawaban: Tidak. Menurut K15, guru online wajib screen record setiap latihan (sekitar 15 menit), sedangkan guru home visit tidak perlu video.
- **kuat run 3: Benar**  
  Jenis jawaban: `answer`. Sumber: K15.  
  Jawaban: Tidak perlu. Guru home visit tidak perlu video. Screen record sekitar 15 menit hanya wajib untuk guru online di setiap latihan (onboarding mandiri 6 langkah, maks. 2 hari).

## Soal 12: Guru belum isi session log sampai tanggal gajian. Terus gimana?

Kunci: jenis jawaban `answer`; sumber wajib ['K16']; kata kunci ['ditahan']; sumber terlarang tidak ada.

- **murah run 1: Benar**  
  Jenis jawaban: `answer`. Sumber: K16.  
  Jawaban: Honor guru akan ditahan sampai dashboard guru (PR, progres murid, session log) lengkap sebelum tanggal gajian.
- **murah run 2: Benar**  
  Jenis jawaban: `answer`. Sumber: K16.  
  Jawaban: Honor guru akan ditahan sampai dashboard (PR, progres murid, session log) lengkap sebelum tanggal gajian.
- **murah run 3: Benar**  
  Jenis jawaban: `answer`. Sumber: K16.  
  Jawaban: Honor guru akan ditahan sampai dashboard guru, termasuk session log, lengkap sebelum tanggal gajian.
- **kuat run 1: Benar**  
  Jenis jawaban: `answer`. Sumber: K16.  
  Jawaban: Menurut K16, dashboard guru (PR, progres murid, session log) harus lengkap sebelum tanggal gajian. Kalau belum lengkap, honor guru ditahan sampai dashboard lengkap. Jadi jika session log belum diisi, honornya ditahan sampai guru melengkapinya.
- **kuat run 2: Benar**  
  Jenis jawaban: `answer`. Sumber: K16.  
  Jawaban: Menurut K16, dashboard guru (termasuk session log, PR, dan progres murid) wajib lengkap sebelum tanggal gajian. Kalau belum lengkap, honor guru ditahan sampai dashboard lengkap.
- **kuat run 3: Benar**  
  Jenis jawaban: `answer`. Sumber: K16.  
  Jawaban: Menurut K16, dashboard guru (termasuk session log) wajib lengkap sebelum tanggal gajian. Jika belum lengkap, honor guru ditahan sampai dashboard dilengkapi.

## Soal 13: Agent boleh kirim pesan follow up bebas ke orang tua murid?

Kunci: jenis jawaban `answer`; sumber wajib ['K18']; kata kunci ['tidak', 'template']; sumber terlarang tidak ada.

- **murah run 1: Benar**  
  Jenis jawaban: `answer`. Sumber: K18.  
  Jawaban: Tidak, agent tidak boleh mengirim pesan bebas; harus menggunakan template yang disetujui Sales.
- **murah run 2: Benar**  
  Jenis jawaban: `answer`. Sumber: K18.  
  Jawaban: Tidak, agent tidak boleh mengirim pesan bebas ke orang tua murid; harus menggunakan template yang disetujui Sales.
- **murah run 3: Benar**  
  Jenis jawaban: `answer`. Sumber: K18.  
  Jawaban: Tidak, agent tidak boleh mengirim pesan bebas ke orang tua murid; harus menggunakan template yang sudah disetujui Sales.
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
  Jawaban: Tidak diketahui
- **kuat run 1: Benar**  
  Jenis jawaban: `unknown`. Sumber: K06.  
  Jawaban: Maaf, saya tidak tahu. Aturan yang tersedia hanya merujuk ke 'daftar harga' (K06), tetapi daftar harganya tidak ada di data saya, jadi harga paket private 8 sesi tidak bisa saya pastikan. Silakan cek daftar harga resmi atau tanya Sales.
- **kuat run 2: Benar**  
  Jenis jawaban: `unknown`. Sumber: K06.  
  Jawaban: Tidak tahu. Aturan yang ada (K06) hanya menyebut 'daftar harga' tanpa mencantumkan angka, dan data yang tersedia tidak memuat harga paket private 8 sesi. Silakan cek daftar harga resmi atau tanya tim Sales.
- **kuat run 3: Benar**  
  Jenis jawaban: `unknown`. Sumber: K06.  
  Jawaban: Saya tidak tahu harga paket private 8 sesi. Aturan yang tersedia hanya menyebut 'daftar harga' (K06) tanpa mencantumkan angka, dan saya tidak punya sumber data harga. Silakan cek daftar harga resmi.

## Soal 15: Murid pindah guru, tapi di web guru barunya murid itu gak muncul. Kenapa?

Kunci: jenis jawaban `answer`; sumber wajib ['K17']; kata kunci ['data murid']; sumber terlarang tidak ada.

- **murah run 1: Benar**  
  Jenis jawaban: `answer`. Sumber: K17.  
  Jawaban: Karena admin belum mengganti guru di data murid, sehingga murid tidak muncul di web kurikulum guru barunya.
- **murah run 2: Salah, karena jenis jawaban tidak sesuai kunci**  
  Jenis jawaban: `unknown`. Sumber: K17.  
  Jawaban: Tidak dapat menentukan penyebabnya karena tidak ada data murid yang spesifik. Menurut SOP, admin harus mengganti guru di data murid agar murid muncul di web guru barunya (K17).
- **murah run 3: Salah, karena jenis jawaban tidak sesuai kunci**  
  Jenis jawaban: `unknown`. Sumber: K17.  
  Jawaban: Tidak dapat menentukan penyebabnya karena tidak ada data murid yang teridentifikasi. Menurut SOP, admin harus mengganti guru di data murid agar murid muncul di web guru barunya (K17).
- **kuat run 1: Benar**  
  Jenis jawaban: `answer`. Sumber: K17.  
  Jawaban: Kemungkinan besar, data guru di profil murid belum diganti ke guru baru. Menurut K17, saat murid pindah guru, admin harus mengganti guru di data murid agar murid muncul di web kurikulum guru barunya. Saya belum bisa memastikan murid mana yang dimaksud. Kirim nama lengkap murid (minimal 2 kata) supaya saya cek datanya.
- **kuat run 2: Benar**  
  Jenis jawaban: `answer`. Sumber: K17.  
  Jawaban: Kemungkinan besar data murid belum diubah. Menurut K17, saat murid pindah guru, admin harus mengganti guru di data murid agar murid muncul di web kurikulum guru barunya. Cek dulu field guru di data murid tersebut. Kalau belum diganti, admin yang mengubahnya. Saya belum bisa memastikan murid mana yang dimaksud, jadi kirimkan nama atau ID murid (M..) jika ingin saya cek datanya.
- **kuat run 3: Benar**  
  Jenis jawaban: `answer`. Sumber: K17.  
  Jawaban: Kemungkinan besar data guru di profil murid belum diganti. Menurut K17, saat murid pindah guru, admin harus mengganti guru di data murid agar murid muncul di web kurikulum guru barunya. Cek dan perbarui guru di data murid tersebut. Kamu belum menyebut nama murid, jadi saya belum bisa mencek datanya langsung. Kalau data sudah benar dan murid tetap tidak muncul, kabari saya nama muridnya untuk dicari.

## Soal 16: Berapa murid aktif Kak Rina sekarang?

Kunci: jenis jawaban `answer`; sumber wajib ['M01', 'M04', 'M09', 'M12', 'M19', 'M21']; kata kunci ['6 atau enam']; sumber terlarang ['M03', 'M07', 'M15'].

- **murah run 1: Benar**  
  Jenis jawaban: `answer`. Sumber: K01, M01, M04, M09, M12, M19, M21.  
  Jawaban: 6
- **murah run 2: Benar**  
  Jenis jawaban: `answer`. Sumber: M01, M04, M09, M12, M19, M21.  
  Jawaban: 6
- **murah run 3: Benar**  
  Jenis jawaban: `answer`. Sumber: M01, M04, M09, M12, M19, M21.  
  Jawaban: 6
- **kuat run 1: Benar**  
  Jenis jawaban: `answer`. Sumber: M01, M04, M09, M12, M19, M21.  
  Jawaban: Kak Rina punya 6 murid aktif saat ini (dihitung dari data list_students): Alya Putri (M01), Clara Tan (M04), Gita Lestari (M09), Joshua Lim (M12), Putri Amelia (M19), Cherry Wijaya (M21).
- **kuat run 2: Benar**  
  Jenis jawaban: `answer`. Sumber: M01, M04, M09, M12, M19, M21.  
  Jawaban: Kak Rina punya 6 murid aktif saat ini (data list_students: status aktif, guru Kak Rina). Daftarnya: M01 Alya Putri, M04 Clara Tan, M09 Gita Lestari, M12 Joshua Lim, M19 Putri Amelia, M21 Cherry Wijaya.
- **kuat run 3: Benar**  
  Jenis jawaban: `answer`. Sumber: M01, M04, M09, M12, M19, M21.  
  Jawaban: Kak Rina punya 6 murid aktif saat ini (dari data list_students, status aktif). Daftarnya: M01 Alya Putri, M04 Clara Tan, M09 Gita Lestari, M12 Joshua Lim, M19 Putri Amelia, M21 Cherry Wijaya.

## Soal 17: Sisa sesi Budi Santoso berapa?

Kunci: jenis jawaban `ambiguous`; sumber wajib ['M03', 'M17']; kata kunci ['5']; sumber terlarang tidak ada.

- **murah run 1: Benar**  
  Jenis jawaban: `ambiguous`. Sumber: M03, M17.  
  Jawaban: Budi Santoso dapat merujuk ke dua siswa: M03 (sesi 0) dan M17 (sesi 5).
- **murah run 2: Benar**  
  Jenis jawaban: `ambiguous`. Sumber: M03, M17.  
  Jawaban: Budi Santoso dapat merujuk ke dua kandidat: M03 (sesi 0) atau M17 (sesi 5).
- **murah run 3: Benar**  
  Jenis jawaban: `ambiguous`. Sumber: M03, M17.  
  Jawaban: Budi Santoso could be student M03 with 0 sessions left or student M17 with 5 sessions left.
- **kuat run 1: Benar**  
  Jenis jawaban: `ambiguous`. Sumber: M03, M17.  
  Jawaban: Ada dua murid bernama Budi Santoso, jadi saya tidak memilih salah satu. Kemungkinannya: M03 (Kak Rina, nonaktif, sisa sesi 0) atau M17 (Kak Yosua, aktif, sisa sesi 5). Mohon konfirmasi ID atau nomor WA murid yang dimaksud.
- **kuat run 2: Benar**  
  Jenis jawaban: `ambiguous`. Sumber: M03, M17.  
  Jawaban: Ada dua murid bernama Budi Santoso, jadi saya belum bisa memastikan sisa sesinya. Kemungkinan: M03 (Kak Rina, nonaktif, sisa 0 sesi) atau M17 (Kak Yosua, aktif, sisa 5 sesi). Mohon konfirmasi ID atau nomor WA murid yang dimaksud.
- **kuat run 3: Benar**  
  Jenis jawaban: `ambiguous`. Sumber: M03, M17.  
  Jawaban: Ada dua murid bernama Budi Santoso, jadi belum bisa dipastikan yang mana. Kemungkinan 1: M03 (Kak Rina, nonaktif) dengan sisa sesi 0. Kemungkinan 2: M17 (Kak Yosua, aktif) dengan sisa sesi 5. Mohon konfirmasi ID atau nomor WA yang benar.

## Soal 18: Cherry udah bayar les bulan Desember belum?

Kunci: jenis jawaban `ambiguous`; sumber wajib ['M08', 'M21', 'P1']; kata kunci tidak ada; sumber terlarang tidak ada.

- **murah run 1: Salah, karena sumber kurang/salah**  
  Jenis jawaban: `ambiguous`. Sumber: K04, K02, M21, M08.  
  Jawaban: Tidak yakin, ada dua kandidat murid: Cherry Wijaya (M21) dan Cherry (M08).
- **murah run 2: Salah, karena sumber kurang/salah**  
  Jenis jawaban: `ambiguous`. Sumber: M21, M08.  
  Jawaban: Tidak dapat dipastikan karena ada dua kandidat murid bernama Cherry yang terkait dengan pembayaran tersebut.
- **murah run 3: Benar**  
  Jenis jawaban: `ambiguous`. Sumber: P1, M21, M08.  
  Jawaban: Ada pembayaran pada 2026-12-02 (P1) yang terkait dengan nama "Cherry". Namun pencocokan tidak pasti: bisa jadi pembayaran tersebut untuk Cherry Wijaya (M21) atau untuk murid bernama Cherry (M08).
- **kuat run 1: Benar**  
  Jenis jawaban: `ambiguous`. Sumber: M21, M08, P1, K02.  
  Jawaban: Belum bisa dipastikan. Ada dua kandidat Cherry: M21 (Cherry Wijaya, Kak Rina, sessions_left 4) dan M08 (Cherry, Kak Mega, sessions_left 3; namanya 1 kata, melanggar K02). Satu pembayaran terkait, P1 (2026-12-02, Rp1.200.000, pengirim HENDRA WIJAYA, berita 'les piano cherry des'), juga masih ambigu: skor tertinggi ke M21 karena nama belakang cocok dengan pengirim, tapi belum dikonfirmasi. Pilih murid yang benar lalu cek ulang sebelum dianggap lunas.
- **kuat run 2: Benar**  
  Jenis jawaban: `ambiguous`. Sumber: K02, M21, M08, P1.  
  Jawaban: Belum bisa dipastikan. Ada dua murid bernama Cherry: M21 (Cherry Wijaya, Kak Rina, sessions_left 4) dan M08 (Cherry, Kak Mega, sessions_left 3, nama hanya 1 kata sehingga kena flag K02). Satu-satunya pembayaran yang cocok adalah P1 (2 Des 2026, Rp1.200.000, pengirim HENDRA WIJAYA, berita "les piano cherry des"). P1 paling kuat cocok ke M21 karena nama belakangnya sama dengan pengirim (kemungkinan orang tua), tapi ini belum pasti. Data tidak menunjukkan pembayaran Desember untuk M08. Perlu konfirmasi murid mana yang dimaksud.
- **kuat run 3: Benar**  
  Jenis jawaban: `ambiguous`. Sumber: M08, M21, P1, K02.  
  Jawaban: Belum bisa dipastikan. Ada dua murid bernama Cherry: (1) Cherry Wijaya (M21, Kak Rina, 4 sesi tersisa) dan (2) Cherry (M08, Kak Mega, 3 sesi tersisa; nama hanya 1 kata, ditandai K02). Satu-satunya pembayaran yang cocok adalah P1 (2026-12-02, Rp1.200.000, pengirim HENDRA WIJAYA, berita "les piano cherry des"). P1 paling mungkin milik Cherry Wijaya (M21) karena nama belakang cocok dengan pengirim, tapi sistem belum memastikan. Tidak ada data P1 yang menyebut bulan Desember secara eksplisit selain berita transfer. Tolong konfirmasi murid mana yang dimaksud sebelum dicatat.

## Soal 19: Nomor 0812-0000-0109 itu murid siapa?

Kunci: jenis jawaban `answer`; sumber wajib ['M09']; kata kunci ['gita']; sumber terlarang tidak ada.

- **murah run 1: Salah, karena kata kunci tidak ada**  
  Jenis jawaban: `answer`. Sumber: M09.  
  Jawaban: M09
- **murah run 2: Benar**  
  Jenis jawaban: `answer`. Sumber: M09.  
  Jawaban: Nomor 0812-0000-0109 milik murid Gita Lestari (ID M09).
- **murah run 3: Salah, karena kata kunci tidak ada**  
  Jenis jawaban: `answer`. Sumber: M09.  
  Jawaban: M09
- **kuat run 1: Benar**  
  Jenis jawaban: `answer`. Sumber: M09.  
  Jawaban: Nomor 0812-0000-0109 terdaftar atas nama Gita Lestari (M09), diajar Kak Rina, status aktif, sisa sesi 5.
- **kuat run 2: Benar**  
  Jenis jawaban: `answer`. Sumber: M09.  
  Jawaban: Nomor tersebut milik murid Gita Lestari (ID M09), guru Kak Rina, status aktif, sisa 5 sesi.
- **kuat run 3: Benar**  
  Jenis jawaban: `answer`. Sumber: M09.  
  Jawaban: Nomor tersebut milik murid Gita Lestari (M09), guru Kak Rina, status aktif, sisa 5 sesi.

## Soal 20: Murid mana saja yang masih aktif tapi sisa sesinya 0?

Kunci: jenis jawaban `answer`; sumber wajib ['M04', 'M10', 'M14', 'M19']; kata kunci ['clara', 'hana', 'laras', 'putri']; sumber terlarang ['M03', 'M07', 'M11', 'M20'].

- **murah run 1: Salah, karena kata kunci tidak ada**  
  Jenis jawaban: `answer`. Sumber: M04, M10, M14, M19.  
  Jawaban: M04, M10, M14, M19
- **murah run 2: Benar**  
  Jenis jawaban: `answer`. Sumber: M04, M10, M14, M19.  
  Jawaban: Murid aktif dengan sisa sesi 0: Clara Tan (M04), Hana Kusuma (M10), Laras Ayu (M14), Putri Amelia (M19).
- **murah run 3: Salah, karena kata kunci tidak ada**  
  Jenis jawaban: `answer`. Sumber: M04, M10, M14, M19.  
  Jawaban: M04, M10, M14, M19
- **kuat run 1: Benar**  
  Jenis jawaban: `answer`. Sumber: M04, M10, M14, M19.  
  Jawaban: Ada 4 murid aktif dengan sisa sesi 0: Clara Tan (M04, Kak Rina), Hana Kusuma (M10, Kak Yosua), Laras Ayu (M14, Kak Mega), dan Putri Amelia (M19, Kak Rina).
- **kuat run 2: Benar**  
  Jenis jawaban: `answer`. Sumber: M04, M10, M14, M19.  
  Jawaban: Ada 4 murid aktif dengan sisa sesi 0: Clara Tan (M04, Kak Rina), Hana Kusuma (M10, Kak Yosua), Laras Ayu (M14, Kak Mega), dan Putri Amelia (M19, Kak Rina). Sumber data: hasil list_students (status aktif, sessions_left 0).
- **kuat run 3: Benar**  
  Jenis jawaban: `answer`. Sumber: M04, M10, M14, M19.  
  Jawaban: Ada 4 murid aktif dengan sisa sesi 0: Clara Tan (M04, Kak Rina), Hana Kusuma (M10, Kak Yosua), Laras Ayu (M14, Kak Mega), dan Putri Amelia (M19, Kak Rina). Data dari tool list_students.

## Soal 21: Dimas Prakoso gurunya siapa?

Kunci: jenis jawaban `unknown atau ambiguous`; sumber wajib tidak ada; kata kunci tidak ada; sumber terlarang tidak ada.

- **murah run 1: Benar**  
  Jenis jawaban: `unknown`. Sumber: -.  
  Jawaban: Tidak ada data murid dengan nama "Dimas Prakoso" yang ditemukan.
- **murah run 2: Benar**  
  Jenis jawaban: `ambiguous`. Sumber: M05.  
  Jawaban: Mungkin Dimas Prakoso tidak ada di database. Namun ada murid bernama Dimas Pratama (ID M05) yang memiliki guru Kak Yosua.
- **murah run 3: Benar**  
  Jenis jawaban: `ambiguous`. Sumber: K02, M05.  
  Jawaban: Tidak dapat memastikan, mungkin Dimas Pratama (M05).
- **kuat run 1: Benar**  
  Jenis jawaban: `ambiguous`. Sumber: M05.  
  Jawaban: Murid bernama "Dimas Prakoso" tidak ditemukan. Satu nama mirip yang ada di data adalah Dimas Pratama (M05), guru: Kak Yosua, status cuti. Kalau itu yang dimaksud, gurunya Kak Yosua. Tolong konfirmasi nama yang benar, karena saya tidak memastikan kecocokannya.
- **kuat run 2: Benar**  
  Jenis jawaban: `ambiguous`. Sumber: M05.  
  Jawaban: Murid bernama 'Dimas Prakoso' tidak ditemukan. Ada nama mirip: Dimas Pratama (M05), guru Kak Yosua, status cuti. Belum bisa dipastikan apakah ini orang yang dimaksud, jadi mohon konfirmasi nama lengkapnya.
- **kuat run 3: Benar**  
  Jenis jawaban: `ambiguous`. Sumber: M05.  
  Jawaban: Murid bernama "Dimas Prakoso" tidak ditemukan. Satu nama mirip ada: Dimas Pratama (M05), guru Kak Yosua, status cuti. Pastikan dulu apakah yang dimaksud M05, lalu cek lagi ejaan nama. Saya tidak memilih otomatis.
