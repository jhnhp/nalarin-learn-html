---
judul: Bumi dan Tata Surya
ringkasan: Matahari dan planet-planetnya, komet dan meteor, rotasi dan zona waktu, revolusi dan musim, fase Bulan, gerhana dan pasang surut, lapisan Bumi, gempa, gunung api, dan tsunami.
status: lengkap
---
Catatan untuk penulis. Bagian ini tidak tampil di situs.

Sumber: buku siswa IPA Kelas VII Edisi Revisi (Kemendikbudristek, 2023), Bab VII, halaman 183–235. Lapisan Bumi, lempeng, gempa, dan gunung api hampir tidak dibahas di buku itu, jadi pelajaran 8 dan 9 memakai sumber lain yang ditautkan di pelajarannya.
Kuis: satu paket, 20 soal; lihat baris "soal:" di tiap berkas. Pelajaran 8 dan 9 tidak punya soal di paket ini. Paket 2 dan 3 hanya ada di aplikasi Kuis; petanya di bawah.
Untuk pemilik kuis: paket 3 nomor 16 memakai 1986 + 76 = 2062, sedangkan NASA memperkirakan komet Halley kembali tahun 2061. Soalnya tidak diubah di sini.

Kekeliruan buku (dicocokkan dengan PDF resmi, 23 Desember 2026). Yang diberi nomor pelajaran sudah diluruskan di sana; yang lain hanya dihindari:
- 189: poros semua planet disebut nyaris tegak lurus. Bumi miring 23,4°, Uranus 97,8° (NASA).
- 191 dan 195: Venus berputar dari timur ke barat, tetapi Uranus ditulis "seperti Venus, dari barat ke timur" (pelajaran 2).
- 194: Jupiter disebut lebih dari dua kali gabungan planet lain. Itu benar untuk massanya, bukan ukurannya.
- 197, Tabel 7.9: jarak Merkurius sampai Mars di model ditulis dalam mm; seharusnya meter: 12,5; 23,3; 32,3; 49,1 (pelajaran 2).
- 200–201: rotasi Bulan 27,3 hari dan revolusinya 29,5 hari disebut nyaris sama. Keduanya 27,3 hari; 29,5 hari adalah lama satu putaran fase (pelajaran 6). Sisi jauhnya difoto Luna 3 tahun 1959 dan tidak selalu gelap.
- 203–204: bulan Pluto disebut lebih besar daripada Pluto (pelajaran 3).
- 206: Eris disebut sedikit lebih besar daripada Pluto. Eris sedikit lebih kecil, tetapi lebih berat (pelajaran 3).
- 215: poros Bumi disebut miring 23° terhadap sumbu rotasinya (pelajaran 5).
- 218: gerhana Bulan disebut 3 kali setahun. Jumlahnya 2 sampai 5 (pelajaran 7).
- 222: "bintang-bintang lain di tata surya". Bintang di tata surya hanya Matahari.
- 233: pemanasan sejak 1880 dikaitkan dengan kenaikan radiasi Matahari 0,1%. Tenaga Matahari tidak bertambah sejak 1950-an: https://science.nasa.gov/climate-change/faq/is-the-sun-causing-global-warming

Cerita (pelajaran 1), satu untuk bab ini: Ptolemaeus, Copernicus 1543, Galileo Januari 1610. Tahun terbit buku Copernicus dan makna fase Venus dari https://science.nasa.gov/solar-system/planetary-motion/. Gambarnya ilustrasi buatan sendiri.
Meteorit Kolang (pelajaran 3): berat, tanggal, dan atap sengnya dari Universitas Arizona State, dalamnya dari Jakarta Post. Nama pemilik rumahnya sengaja tidak ditulis; rumah di gambar rekaan.

Fakta yang dipakai alat dan simulasi, tetapi tidak bertautan di pelajaran (halamannya sudah dibuka):
- Garis tengah Matahari 1,4 juta km: https://science.nasa.gov/sun/facts
- Meteor masuk 11–72 km/detik dan cahayanya padam di 15–20 km: https://amsmeteors.org/fireballs/faq/ ; mulai menyala sekitar 97–100 km: Scientific American, tautannya di pelajaran 3
- Gerhana Matahari 2028: https://eclipse.gsfc.nasa.gov/SEdecade/SEdecade2021.html ; gerhana Bulan: https://eclipse.gsfc.nasa.gov/LEdecade/LEdecade2021.html
- Suhu dasar kerak 200–400 °C: https://education.nationalgeographic.org/resource/crust/
- Besi meleleh pada 1.538 °C: https://periodic-table.rsc.org/element/26/iron
- Selisih S dan P menjadi jarak: https://www.mtu.edu/geo/community/seismology/learn/earthquake-epicenter/
- Gunung api di peta pelajaran 8: 72 gunung di Indonesia yang berstatus "Historical" di basis data Global Volcanism Program, Smithsonian, lewat berkas volcano_db.csv milik Plotly.

Yang dihitung sendiri dengan pustaka ephem: akhir gerak mundur Mars (awal April 2027), jam Matahari terbenam di Banda Aceh dan Jayapura (pelajaran 4), banyaknya Bulan baru tahun 2028, dan gerhana 22 Juli 2028 di Jakarta (88,9%, puncaknya 08.55; situs yang ditautkan menulis 89%, 08.54).

Yang akan kedaluwarsa: Mars mundur awal 2027 (pelajaran 1), gerhana 22 Juli dan 31 Desember 2028 serta simulasi "Gerhana 2028" (pelajaran 7), jumlah bulan planet (pelajaran 2, lembar fakta NASA Desember 2026), 127 gunung api aktif (pelajaran 9, Badan Geologi Desember 2025), dan syarat hilal Kementerian Agama (pelajaran 6).
Yang belum dipakai karena hanya ada di blog: semboyan "20-20-20" untuk tsunami.

Alat, semuanya di alat/tatasurya.js (pelajaran 1–3) dan alat/bumi.js (pelajaran 5–9), langkah ujinya di uji-alat.js:
- "mundur": letak Bumi dan Mars dari unsur orbit rata-rata JPL, 1 November 2026 sampai 25 Juni 2027.
- "jatuh": hitungan sederhana hambatan udara dan penguapan; batu yang besar juga bisa pecah, dan itu tidak dihitung.
- "komet": orbit contoh, jarak rata-rata 3 satuan astronomi, kelonjongan 0,8.
- "kabisat": geserannya rata-rata, jadi naik turun kurang dari sehari di antara dua tahun kabisat tidak digambar.
- "malam": pukul 19.00 WIB, suku-suku utama gerak Bulan (Meeus). Dibandingkan dengan ephem, selisihnya paling besar 0,53°.
- "pasang": dermaga rekaan. Ayunan dari Bulan 53 cm dan dari Matahari 24,5 cm. Keterlambatan pasang sesudah Bulan lewat tidak digambar.
- "turun": suhu di antara batas lapisan ditarik lurus.
- "lempeng": 4,5 cm setahun seperti di barat Sumatra, jadi 45 km tiap sejuta tahun. Gambarnya tidak sesuai skala.
- "gempa": gempa rekaan di selatan Jawa. Gelombang P 6,5 dan S 3,8 km/detik, jadi satu detik selisih berarti 9 km. Kedalaman gempanya diabaikan.
- "evakuasi": pantai rekaan. Air tiba menit ke-20 (BMKG), jalan kaki 14 menit.

Simulasi 3D di sim/: rotasi (hari ekuinoks), musim (tahun 2027, pembiasan udara diabaikan), bulan, dan gerhana. Benda langitnya di langit.js.
- Gerhana: letaknya dihitung dari suku-suku utama teori gerak Bulan dan Matahari. Waktu puncak kelima gerhananya memakai angka NASA, karena hitungan kasarnya bisa meleset sekitar 10 menit. Jarak Bulan dipendekkan 6,5 kali, dan itu ditulis di panelnya.
- Simulasi lama tata-surya dan fase-bulan sudah diganti dan dihapus. Tidak ada bab lain yang memakainya.

Gambar: dari Blender, adegannya di contoh/blender/adegan_tatasurya7.py dan adegan_bumi7.py (jalan dan pejalannya dari adegan_gerak.py), ukuran akhirnya di contoh/blender/daftar-render.json. Empat gambar sim-*.webp adalah potret simulasinya sendiri.
- Peta permukaan Bumi: NASA Blue Marble, lewat paket npm three-globe. Peta lampu kota: NASA Black Marble 2016 (NASA Earth Observatory, Suomi NPP VIIRS), lewat paket npm @johnmorrisdotca/chikyu-earth. Gambar NASA umumnya bebas hak cipta.
- Peta Bulan: CGI Moon Kit, https://svs.gsfc.nasa.gov/4720 (NASA's Scientific Visualization Studio).
- Garis pantai Indonesia dan Jawa: Natural Earth 1:10 juta (domain publik), lewat paket npm world-atlas, disimpan di contoh/blender/peta_indonesia.json. Batas zona waktunya disederhanakan.
- Batas lempeng: Bird (2003), lisensi ODC-By.

Peta paket kuis yang tidak dipasang di Learn (paket:nomor → pelajaran):
- 1: 2:1, 2:17, 3:1
- 2: 2:2, 2:3, 2:8, 3:2, 3:7
- 3: 2:4, 2:16, 3:3, 3:16
- 4: 2:13, 2:14, 3:4, 3:11, 3:13, 3:17
- 5: 2:7, 2:18, 3:20
- 6: 2:9, 3:8, 3:14
- 7: 2:10, 2:19, 3:9, 3:18
- 8: 2:5, 2:11, 3:5, 3:10, 3:19
- 9: 2:6, 2:12, 2:15, 2:20, 3:6, 3:12, 3:15
