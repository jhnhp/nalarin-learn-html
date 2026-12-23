---
judul: Bilangan, Umur, dan Ukuran
soal: 11, 12, 13, 16
ringkas: Pilih bilangan dua angka, tukar angkanya, lalu kurangkan. Hasilnya selalu bisa ditebak, dan alasannya ada di satu persamaan.
pola: matematika
skrip: spldv
---
## Teka-teki | Hasil yang selalu bisa ditebak

:::tebak kelipatan
Tulis bilangan dua angka, misalnya 83. Tukar angkanya menjadi 38, lalu kurangkan. Hasilnya selalu kelipatan berapa?
- 5
- 7
- * 9
terbukti: $83 - 38 = 45$, dan 45 adalah kelipatan 9. Coba bilangan lain di alat berikutnya.
meleset: $83 - 38 = 45$. Bilangan 45 memang kelipatan 5, tetapi coba 72: $72 - 27 = 45$, dan 71: $71 - 17 = 54$. Yang selalu cocok hanya 9.
:::

:::alat tukar Tukar angkanya
Geser kedua angka, lalu baca selisihnya.
misi: enam | Temukan bilangan yang selisihnya 36
misi: teka | Temukan bilangan yang jumlah angkanya 9 dan selisihnya 45
:::

:::tanya
Bagaimana menulis "bilangan dua angka" dengan huruf?
:::

## Cari polanya | Angka dan nilainya berbeda

Angka 8 di bilangan 83 bernilai 80. Jadi kalau angka puluhannya $p$ dan satuannya $s$:

$$\text{semula} = 10p + s$$
$$\text{ditukar} = 10s + p$$

Selisihnya $(10p + s) - (10s + p) = 9p - 9s = 9(p - s)$. Itu sebabnya selalu kelipatan 9.

## Kenapa begitu | Umur bergerak bersama

Setahun lagi semua orang bertambah satu tahun. Karena itu **selisih umur tidak pernah berubah**, tetapi perbandingannya berubah.

:::svg gambar/umur.svg
Contoh rekaan. Selisih umur ibu dan anak selalu 28 tahun, padahal perbandingannya turun dari 5 kali menjadi 3 kali, lalu 2 kali.
:::

Umur $n$ tahun lagi ditulis $u + n$, dan umur $n$ tahun yang lalu ditulis $u - n$. **Semua** orang di soal ikut digeser.

## Rumus dan syaratnya | Kamus kecil

| Kalimat | Persamaan |
|---|---|
| Selisih dua bilangan 6 | $x - y = 6$, dengan $x$ yang lebih besar |
| Bilangan pertama 5 lebihnya dari dua kali yang kedua | $x = 2y + 5$ |
| Panjangnya 3 cm lebih dari lebarnya | $p = l + 3$ |
| Keliling persegi panjang 40 cm | $2p + 2l = 40$, atau $p + l = 20$ |
| Empat tahun lagi, umur A dua kali umur B | $a + 4 = 2(b + 4)$ |

## Contoh bertahap | Tiga cerita, satu cara

:::bertahap
### Umur ibu dan anak
Empat tahun yang lalu, umur Bu Ratna 7 kali umur Sinta. Sekarang jumlah umur mereka 48 tahun. Berapa umur mereka sekarang?
1. Misalkan umur sekarang $r$ untuk Bu Ratna dan $s$ untuk Sinta. Jumlahnya $r + s = 48$.
2. Empat tahun yang lalu umur mereka $r - 4$ dan $s - 4$, jadi $r - 4 = 7(s - 4)$.
3. Buka kurungnya: $r = 7s - 24$.
4. Substitusi ke jumlahnya: $7s - 24 + s = 48$, jadi $8s = 72$ dan $s = 9$.
5. Maka $r = 48 - 9 = 39$. Periksa empat tahun yang lalu: 35 dan 5, tepat 7 kali.
### Persegi panjang
Keliling sebuah taman 60 m. Panjangnya dua kali lebarnya. Berapa luasnya?
1. Setengah keliling: $p + l =$ [[30]]
2. Karena $p = 2l$, maka $3l = 30$ dan $l =$ [[10]]
3. Panjangnya $p =$ [[20]]
4. Yang ditanyakan luasnya: [[200]] m².
### Dua bilangan
Jumlah dua bilangan 50. Bilangan yang besar 2 kurangnya dari tiga kali yang kecil. Berapa hasil kali keduanya?
jawab: 481
keliru: 13 | Itu bilangan yang kecil. Yang ditanyakan hasil kalinya.
keliru: 37 | Itu bilangan yang besar. Yang ditanyakan hasil kalinya.
keliru: 24 | Itu selisihnya.
bahas: $x + y = 50$ dan $x = 3y - 2$. Substitusi: $4y - 2 = 50$, jadi $y = 13$ dan $x = 37$. Hasil kalinya $13 \times 37 = 481$.
:::

## Jebakan umum | Kalimat yang menipu

:::jebakan
### Hanya satu orang yang bertambah tua
salah: $a + 4 = 2b$
benar: $a + 4 = 2(b + 4)$
Empat tahun lagi umur B juga bertambah 4.
### Bilangan dua angka ditulis berdampingan
salah: Bilangannya $ps$
benar: Bilangannya $10p + s$
$ps$ berarti $p \times s$. Untuk 83, itu 24.
### Keliling dianggap satu panjang dan satu lebar
salah: Keliling 60 berarti $p + l = 60$
benar: Keliling 60 berarti $p + l = 30$
Persegi panjang punya dua panjang dan dua lebar.
:::

## Cek | Uji pemahamanmu

:::cek
Jumlah angka sebuah bilangan dua angka adalah 12. Kalau ditukar, bilangannya bertambah 18. Bilangan semula adalah …
- [ ] 75
- [x] 57
- [ ] 39
- [ ] 66
Petunjuk: Bertambah berarti angka satuannya lebih besar. Selisih kedua angkanya $18 : 9$.
Pembahasan: $s - p = 2$ dan $p + s = 12$, jadi $s = 7$ dan $p = 5$. Bilangannya 57, dan $75 - 57 = 18$.
:::

:::cek
Sekarang umur Pak Hadi 5 kali umur cucunya. Sepuluh tahun lagi umurnya 3 kali umur cucunya. Dengan $h$ dan $c$ umur sekarang, persamaan keduanya adalah …
- [ ] $h + 10 = 3c$
- [ ] $h = 3(c + 10)$
- [ ] $h + 10 = 3c + 10$
- [x] $h + 10 = 3(c + 10)$
Petunjuk: Sepuluh tahun lagi, siapa saja yang bertambah tua?
Pembahasan: Umur keduanya bertambah 10, dan yang dikali 3 adalah umur cucu saat itu: $h + 10 = 3(c + 10)$. Bersama $h = 5c$, hasilnya $c = 10$ dan $h = 50$.
:::

:::cek
Dua sudut saling berpelurus. Sudut yang besar 30° lebih dari dua kali yang kecil. Besar sudut yang kecil adalah …
- [x] 50°
- [ ] 130°
- [ ] 75°
- [ ] 20°
Petunjuk: Dua sudut berpelurus jumlahnya 180°.
Pembahasan: $b + k = 180$ dan $b = 2k + 30$. Substitusi: $3k + 30 = 180$, jadi $k = 50$ dan $b = 130$. Pilihan 20° muncul kalau jumlahnya dianggap 90°.
:::
