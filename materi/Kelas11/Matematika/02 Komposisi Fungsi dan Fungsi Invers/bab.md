---
judul: Komposisi Fungsi dan Fungsi Invers
ringkasan: Menggabungkan dua fungsi, memeriksa kapan keduanya bisa disambung, dan membalik fungsi untuk mencari masukannya.
status: lengkap
---
Catatan untuk penulis. Bagian ini tidak tampil di situs.

Sumber: buku siswa Matematika Kelas XI Edisi Revisi (Kemendikbudristek, 2024), Bab 2, halaman 81–128. Urutan pelajarannya mengikuti buku: ingat fungsi (83–88), operasi fungsi (88–98), pengertian dan syarat komposisi (99–105), sifatnya (105–106), injektif sampai bijektif (108–112), fungsi invers dan grafiknya (113–122), lalu invers komposisi (122–123).

Kuis: satu paket di Learn, 20 soal; lihat baris "soal:" di tiap berkas. Di repo Kuis ada dua paket lagi (soal_paket_2.json dan soal_paket_3.json) yang belum disalin ke Learn. Jenis soalnya sudah diajarkan di sini: domain dengan 1/√ dan dua syarat (pelajaran 1, 3, dan 5), menyusun tiga fungsi (6), mencari fungsi yang tertutup (7), invers pecahan (9), membaca invers dari grafik dan domain kuadrat yang dipotong (10), serta dua proses berurutan (12).

Kekeliruan buku (dicocokkan dengan PDF resmi, 23 Desember 2026):
- Halaman 83, Gambar 2.2: titik di grafik tidak cocok dengan label jarak 30 sampai 360 mil.
- Halaman 86, Gambar 2.6: grafik y = x³ ditandai lewat (−0,5; 0), seharusnya (−0,5; −0,125).
- Halaman 87: ℝ disebut himpunan bilangan bulat positif, seharusnya bilangan riil (diluruskan di pelajaran 1).
- Halaman 96: "f dan D" seharusnya f dan g, dan pembagi g tidak boleh bernilai 0, bukan f (diluruskan di pelajaran 3).
- Halaman 102: teksnya memakai r(t) = 0,08t, tetapi kepala Tabel 2.3 menulis 0,8t.
- Halaman 111, Gambar 2.26: diagram tengah (p→1, q→2, r→3) diberi nama "Bukan Surjektif", padahal surjektif dan bahkan bijektif. Himpunan kanannya juga diberi nama "Range", seharusnya kodomain (diluruskan di pelajaran 8).
- Halaman 114, Gambar 2.29: angka paling kiri di sumbu x tertulis −4, seharusnya −8.
- Halaman 115, Tabel 2.6: judulnya "Sisi dan Volume Kubus", tetapi isinya luas permukaan.
- Halaman 118: "invers suatu fungsi pasti merupakan suatu fungsi juga" bertentangan dengan halaman 114. Yang pasti ada hanya relasi inversnya (diluruskan di pelajaran 10).
- Halaman 122, Gambar 2.34: masukan f⁻¹ ditulis x, seharusnya y.
- Halaman 125 nomor 3: yang naik lalu turun adalah ketinggian bola, bukan jarak tempuhnya.
- Halaman 127 nomor 10: h = ½gt² dipakai untuk hang time, padahal t di situ hanya waktu turunnya. Lama di udara T = 2√(2h/g), jadi h = ⅛gT² (diluruskan di pelajaran 12).
- Halaman 105 mensyaratkan range g bagian dari domain f. Di pelajaran 5 dibahas tiga keadaan: seluruhnya masuk, sebagian masuk sehingga domainnya dipersempit, dan tidak ada yang masuk.

Yang berubah dari bab lama:
- Perkalian dan pembagian fungsi (pelajaran 3) dan grafik invers (pelajaran 10) menjadi pelajaran sendiri. Semua alamat lama tetap dipakai.
- Simulasi lama komposisi.html dan invers.html diganti alat dua-mesin (pelajaran 4) dan cermin (pelajaran 10), karena hurufnya terlalu kecil di HP. Berkasnya tetap ada di folder sim.

Cerita mesin sandi (pelajaran 11): biografi Marian Rejewski di MacTutor, Universitas St Andrews (Biro Sandi Warsawa, bersama Różycki dan Zygalski, teori permutasi, 1932–1933, pertemuan Juli 1939), dan Feature Column American Mathematical Society tentang Enigma (urutan alatnya, dan setelan menulis sama dengan setelan membaca). Alat sandi di pelajaran itu buatan sendiri: delapan huruf, satu cakram, dan cakramnya tidak berputar sendiri. Mesin aslinya memakai 26 huruf dan tiga cakram.

Peredam bising (pelajaran 2): BBC Science Focus.

Alat 2D ada di alat/komposisi.js, langkah misinya di uji-alat.js. Gambar benda dan latarnya dirender dari contoh/blender/adegan_m11_fungsi.py (ilustrasi), daftarnya di daftar-render-sma-11-mtk2.json.

Angka contoh, bukan data: harga dan biaya kaus, sewa bus, tarif taksi, jarak berhenti mobil (waktu reaksi 1 detik dan perlambatan 5 m/s²), peredam motor, diskon 15% dan potongan Rp40.000, pengisian mobil listrik (20% di awal, 1,5% per menit, 4 km per 1%), serta suhu jalur pendakian (27 °C di kaki gunung, turun 6 °C per km). Percepatan gravitasi dibulatkan menjadi 10 m/s².
