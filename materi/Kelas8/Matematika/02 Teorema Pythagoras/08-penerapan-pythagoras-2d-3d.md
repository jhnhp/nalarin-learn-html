---
judul: Memakai Pythagoras di Sekitarmu
soal: 7, 8, 12, 13, 15, 19, 20
ringkas: Gambar dulu, cari sudut siku-sikunya, baru hitung. Kadang segitiganya harus kamu buat sendiri.
pola: matematika
sampul: gambar/buka-seluncur.webp
skrip: segitiga
---
## Teka-teki | Sepanjang apa papannya?

![Dua anak di perosotan taman bermain dengan tangga tegak dan papan miring](gambar/buka-seluncur.webp)

Misalkan puncak perosotan 2 m dari tanah. Ujung bawah papannya 2,1 m dari titik tepat di bawah puncak.

:::tebak papan
Kira-kira berapa panjang papan luncurnya?
- 2,1 m
- * 2,9 m
- 4,1 m
terbukti: Tinggi dan jarak mendatar mengapit sudut siku-siku. $\sqrt{2^2 + 2,1^2} = \sqrt{8,41} = 2,9$ m.
meleset: Papan lebih panjang daripada 2,1 m dan lebih pendek daripada $2 + 2,1$ m. $\sqrt{2^2 + 2,1^2} = 2,9$ m.
:::

## Cari polanya | Ukuran layar dalam inci

Ukuran layar televisi disebut dengan panjang [diagonalnya dalam inci](https://support.tcl.com/en_US/how-is-the-screen-size-of-a-television-determined). [Satu inci sama dengan 2,54 cm](https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b8).

:::alat layar Rancang layar 50 inci
Ubah lebar dan tingginya.
misi: lebar | Buat layar 50 inci yang lebarnya sekitar 1,8 kali tingginya
misi: persegi | Buat layar 50 inci yang hampir persegi
:::

Bandingkan luas keduanya. Sama-sama 50 inci, tetapi luasnya berbeda.

## Kenapa begitu | Segitiganya sering tersembunyi

:::svg gambar/cari-siku.svg
Tambahkan satu garis bantu supaya sudut siku-sikunya terlihat.
:::

## Rumus dan syaratnya | Empat langkah

:::definisi Dari cerita ke segitiga
1. Gambar keadaannya dan tulis ukurannya.
2. Cari atau buat sudut siku-siku.
3. Tentukan yang dicari: sisi miring atau sisi siku-siku.
4. Hitung, lalu periksa apakah jawabannya masuk akal.
:::

Dinding dan tanah dianggap tegak lurus, begitu juga arah utara dan timur. Tulis anggapan ini kalau soalnya tidak menyebutkannya.

## Contoh bertahap | Dari melihat sampai bisa sendiri

:::bertahap
### Gantungan baju
gambar: gambar/gantungan.svg
Gantungan baju berbentuk segitiga sama kaki. Alasnya 48 cm dan kedua kakinya 30 cm. Berapa tingginya?
1. Garis tinggi membagi alas menjadi dua bagian, masing-masing 24 cm.
2. Kaki 30 cm adalah sisi miringnya, jadi kuadratnya dikurangkan.
3. $t^2 = 30^2 - 24^2 = 900 - 576 = 324$, jadi $t = 18$ cm.
### Papan nama
Papan nama berbentuk trapesium siku-siku. Sisi sejajarnya 20 cm dan 13 cm, tingginya 24 cm. Berapa sisi miringnya?
1. Tarik garis tegak dari ujung sisi pendek. Sisi mendatar segitiganya $20 - 13 =$ [[7]] cm.
2. Jumlah kuadratnya $7^2 + 24^2 =$ [[625]]
3. Sisi miringnya [[25]] cm.
### Giliranmu
Dua tiang tegak setinggi 14 m dan 5 m berjarak 40 m. Kabel direntangkan lurus dari puncak ke puncak. Berapa panjang kabelnya?
jawab: 41
satuan: m
keliru: 42,38 | Sisi tegak segitiganya bukan 14 m, tetapi selisih tinggi kedua tiang.
keliru: 49 | Itu jumlah panjangnya. Jumlahkan kuadratnya.
keliru: 40,31 | Pakai selisih tinggi $14 - 5 = 9$ m.
bahas: Selisih tingginya 9 m. $\sqrt{40^2 + 9^2} = \sqrt{1.681} = 41$ m.
:::

## Jebakan umum | Jangan buru-buru

:::jebakan
### Memakai seluruh alas
salah: Tinggi segitiga sama kaki dihitung dengan alas penuh
benar: Tinggi segitiga sama kaki dihitung dengan setengah alas
Garis tinggi membagi alasnya menjadi dua.
### Lupa tinggi mata atau tangan
salah: Tinggi yang dihitung dari mata langsung dianggap tinggi dari tanah
benar: Tambahkan tinggi mata dari tanah
Gambar akan menunjukkan dari mana segitiganya dimulai.
:::

## Cek | Uji pemahamanmu

:::cek
Diagonal persegi panjang 61 cm dan lebarnya 11 cm. Luasnya …

- [ ] 671 cm²
- [ ] 550 cm²
- [ ] 330 cm²
- [x] 660 cm²

Petunjuk: Cari panjangnya dulu.
Pembahasan: Panjangnya $\sqrt{61^2 - 11^2} = \sqrt{3.600} = 60$ cm. Luasnya $60 \times 11 = 660$ cm².
:::

:::cek
Kapal berlayar 5 km ke timur, 9 km ke utara, lalu 7 km ke timur. Berapa jarak lurusnya dari tempat berangkat?

- [x] 15 km
- [ ] 21 km
- [ ] $\sqrt{155}$ km
- [ ] 11 km

Petunjuk: Gabungkan dulu semua gerak ke timur.
Pembahasan: Ke timur $5 + 7 = 12$ km dan ke utara 9 km. Jaraknya $\sqrt{144 + 81} = 15$ km.
:::

:::cek
Dua layar sama-sama 50 inci, tetapi bentuknya berbeda. Pernyataan yang benar adalah …

- [ ] Luas keduanya pasti sama
- [x] Diagonalnya sama, luasnya bisa berbeda
- [ ] Lebar keduanya pasti sama
- [ ] Kelilingnya pasti sama

Petunjuk: Apa yang diukur dalam inci?
Pembahasan: Yang sama hanya diagonalnya. Lebar dan tinggi bisa berubah selama jumlah kuadratnya tetap.
:::
