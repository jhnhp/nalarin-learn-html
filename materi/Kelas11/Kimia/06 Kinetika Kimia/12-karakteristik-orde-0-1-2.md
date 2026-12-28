---
judul: Grafik Orde Reaksi
soal: 3
ringkas: Bentuk grafik laju terhadap konsentrasi menunjukkan ordenya, yaitu mendatar, lurus miring, atau melengkung naik.
pola: sains
sampul: gambar/gerbang-tol.webp
skrip: kinetika
---

## Masalah | Gerbang tol yang penuh

![Gerbang tol dengan tiga gardu. Mobil mengantre panjang di ketiga lajur, dan hanya beberapa mobil yang sudah lewat](gambar/gerbang-tol.webp)

Setiap gardu hanya melayani satu mobil. Mobil lain menunggu giliran.

:::tanya
Kalau antreannya dua kali lebih panjang, apakah mobil yang lewat tiap menit juga dua kali?
:::

## Tebak dulu | Antrean yang makin panjang

:::tebak antrean
Antreannya bertambah dari 20 menjadi 40 mobil. Mobil yang lewat tiap menit …
- dua kali
- * tetap
- setengahnya
terbukti: Gerbangnya yang membatasi, bukan jumlah mobilnya. Ada juga reaksi yang seperti ini.
meleset: Jumlahnya tetap, karena gerbangnya yang membatasi. Ada juga reaksi yang seperti ini.
:::

## Simulasi | Tiga reaksi, tiga bentuk

:::alat bentuk Laju di setiap konsentrasi
Ukur sedikitnya tiga konsentrasi untuk setiap reaksi. Satu detik diputar lambat.
misi: datar | Temukan reaksi yang grafiknya mendatar
misi: lurus | Temukan reaksi yang grafiknya lurus miring
misi: lengkung | Temukan reaksi yang grafiknya melengkung naik
:::

## Konsep dan contoh | Membaca orde dari grafik

:::svg gambar/tiga-orde.svg
Laju terhadap konsentrasi. Titiknya pada 1, 2, dan 3 kali konsentrasi awal.
:::

:::bertahap
### Bandingkan dua titik
gambar: gambar/baca-orde-1.svg
Berapa orde reaksi ini?
1. Dari 0,1 ke 0,2 M, konsentrasinya 2 kali.
2. Lajunya dari 0,02 ke 0,04 M/⁠s, juga 2 kali.
3. $2^x = 2$, jadi $x = 1$. Reaksinya berorde 1.
### Grafik melengkung
gambar: gambar/baca-orde-2.svg
Bandingkan titik 0,1 M dan 0,3 M.
1. Konsentrasinya menjadi [[3]] kali.
2. Lajunya dari 0,05 ke 0,45 M/⁠s, menjadi [[9]] kali.
3. $3^x = 9$, jadi ordenya [[2]]
### Isi yang hilang
gambar: gambar/baca-orde-3.svg
Reaksi ini berorde 2. Berapa lajunya pada 0,3 M?
jawab: 0,27
satuan: M/⁠s
keliru: 0,09 | Itu kalau ordenya 1. Pada orde 2, tiga kali konsentrasi berarti sembilan kali laju.
keliru: 0,18 | Pangkat dua dari 3 itu 9, bukan 6.
keliru: 0,03 | Itu kalau ordenya 0. Grafik ini tidak mendatar.
bahas: Konsentrasinya 3 kali, jadi lajunya $3^2$, yaitu 9 kali. Hasilnya $9 \times 0,03$, yaitu 0,27 M/⁠s.
:::

:::jebakan
### Mendatar berarti berhenti?
salah: Pada orde 0, reaksinya tidak berjalan
benar: Reaksinya **tetap berjalan**, dan lajunya selalu sama
Mobil di gerbang tol juga terus lewat. Jumlahnya tiap menit saja yang tidak berubah.
:::

## Di dunia nyata | Orde di dalam tubuh

:::nyata
### Obat yang keluar dari tubuh
ikon: pil
Kebanyakan obat [keluar dengan orde 1](https://www.ncbi.nlm.nih.gov/books/NBK554498/). Makin banyak obat di dalam tubuh, makin besar lajunya. Karena itu, dalam selang waktu yang sama selalu tersisa setengahnya.
### Enzim yang kewalahan
ikon: enzim
Kalau zat yang harus dipotong sangat banyak, semua enzim sudah sibuk. Menambah zat itu tidak menambah laju lagi, seperti orde 0.
:::

## Cek | Uji pemahamanmu

:::cek
Grafik laju terhadap [A] berupa garis lurus miring dari titik nol. Persamaan lajunya …

- [ ] $r = k$
- [ ] $r = k[\mathrm{A}]^2$
- [x] $r = k[\mathrm{A}]$
- [ ] $r = k[\mathrm{A}]^3$

Petunjuk: Kalau [A] 2 kali, laju di garis itu menjadi berapa kali?
Pembahasan: Pada garis lurus dari titik nol, laju sebanding dengan [A]. Itu orde 1.
:::

:::cek
Pada [A] 0,2 M lajunya 0,06 M/⁠s. Pada 0,4 M lajunya 0,24 M/⁠s. Bentuk grafiknya …

- [ ] mendatar
- [ ] lurus miring dari titik nol
- [ ] turun
- [x] melengkung naik

Petunjuk: Konsentrasinya 2 kali. Lajunya berapa kali?
Pembahasan: Lajunya 4 kali, jadi ordenya 2. Grafik orde 2 melengkung naik.
:::

:::cek
Amonia terurai di kawat tungsten yang panas dengan orde 0. Mengapa menambah amonia tidak mempercepat reaksinya?

- [ ] Amonianya sudah habis
- [x] Permukaan kawatnya sudah penuh
- [ ] Molekulnya berhenti bergerak
- [ ] Kawatnya menjadi dingin

Petunjuk: Apa yang menjadi "gerbang tol" di reaksi ini?
Pembahasan: Reaksinya terjadi di permukaan kawat. Kalau semua tempat terisi, amonia lain harus menunggu.
:::
