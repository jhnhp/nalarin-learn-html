---
judul: Dari Cerita ke Persamaan
soal: 16
ringkas: Bingkai foto, kereta yang dipercepat, dan pagar kebun ternyata berakhir di persamaan yang sama bentuknya.
pola: matematika
sampul: gambar/foto-berbingkai.webp
skrip: kuadrat
---

## Teka-teki | Bingkai seluas fotonya

![Foto gunung dan danau berbingkai kayu di dinding, di atas lemari dengan vas dan buku](gambar/foto-berbingkai.webp)

Sebuah foto berukuran $18 \times 12$ cm akan diberi bingkai yang lebarnya sama di keempat sisi. Luas bingkainya ingin dibuat sama dengan luas fotonya.

:::tebak lebar-bingkai
Kira-kira berapa lebar bingkainya?
- * 3 cm
- 6 cm
- 9 cm
terbukti: Bingkai 3 cm sudah menambah luas sebanyak luas fotonya.
meleset: Ternyata cukup 3 cm, karena bingkainya mengelilingi keempat sisi.
:::

## Cari polanya | Lebarkan bingkainya

:::alat bingkai Atur lebar bingkainya
misi: seluruh | Buat luas seluruhnya 280 cm²
misi: sama | Buat luas bingkai sama dengan luas foto
:::

## Kenapa begitu | Bertambah di dua sisi

Bingkai ada di kiri dan di kanan, jadi panjangnya bertambah $2x$, bukan $x$. Begitu juga lebarnya. Luas seluruhnya harus dua kali luas foto, yaitu 432 cm².

$$(18 + 2x)(12 + 2x) = 432$$
$$x^2 + 15x - 54 = 0$$
$$(x + 18)(x - 3) = 0$$

Akarnya $-18$ dan 3. Bingkai tidak mungkin selebar $-18$ cm, jadi jawabannya 3 cm.

## Rumus dan syaratnya | Empat langkah

:::alur Dari cerita ke jawaban
Misalkan yang ditanyakan sebagai x
Tulis hubungannya menjadi persamaan
**Selesaikan persamaannya**
Cocokkan setiap akar dengan ceritanya
- Tidak masuk akal, misalnya panjang negatif: buang
- Masuk akal: tulis dengan satuannya
:::

## Contoh bertahap | Bilangan, kereta, dan pagar

:::bertahap
### Dua bilangan berurutan
Hasil kali dua bilangan bulat positif yang berurutan adalah 156. Berapa kedua bilangan itu?
1. Misalkan bilangannya $x$ dan $x + 1$.
2. Persamaannya $x(x + 1) = 156$, atau $x^2 + x - 156 = 0$.
3. Faktorkan: $(x + 13)(x - 12) = 0$, jadi $x = 12$ atau $x = -13$.
4. Yang diminta bilangan positif, jadi jawabannya 12 dan 13.
### Kereta yang dipercepat
Jarak dua stasiun 240 km. Kalau kecepatannya dinaikkan 20 km/jam, kereta tiba 1 jam lebih cepat. Berapa kecepatannya semula?
1. Selisih waktunya 1 jam: $\frac{240}{v} - \frac{240}{v + 20} = 1$.
2. Kalikan semuanya dengan $v(v + 20)$, lalu rapikan: $v^2 + 20v -$ [[4.800|4800]] $= 0$.
3. Faktorkan: $(v + 80)(v - 60) = 0$, jadi $v =$ [[60]] km/jam.
4. Periksa: semula [[4]] jam, setelah dipercepat 3 jam. Selisihnya 1 jam.
### Pagar kebun
Kebun persegi panjang dikelilingi pagar 34 m dan luasnya 60 m². Berapa panjang sisi yang lebih panjang?
jawab: 12
satuan: m
keliru: 5 | 5 m adalah sisi yang lebih pendek.
keliru: 17 | 17 m adalah jumlah panjang dan lebarnya.
bahas: Panjang ditambah lebar 17 m, jadi $x(17 - x) = 60$ atau $x^2 - 17x + 60 = 0$. Akarnya 5 dan 12.
:::

## Jebakan umum | Hitungannya benar, jawabannya belum

:::jebakan
### Menulis semua akar
salah: Lebar bingkainya $-18$ cm atau 3 cm
benar: Lebar bingkainya 3 cm
Persamaan tidak tahu bahwa yang dicari adalah panjang. Kamu yang memeriksanya.
### Bingkai hanya ditambahkan sekali
salah: Panjang seluruhnya $18 + x$
benar: Panjang seluruhnya $18 + 2x$
:::

## Cek | Uji pemahamanmu

:::cek
Selisih dua bilangan positif adalah 4 dan hasil kalinya 96. Bilangan yang lebih besar adalah …

- [ ] 8
- [ ] 16
- [x] 12
- [ ] 24

Petunjuk: Misalkan bilangan kecilnya $x$, jadi yang besar $x + 4$.
Pembahasan: $x^2 + 4x - 96 = 0$, jadi $(x + 12)(x - 8) = 0$. Bilangannya 8 dan 12. 8 adalah bilangan yang lebih kecil.
:::

:::cek
Hipotenusa sebuah segitiga siku-siku 13 cm. Kedua sisi tegaknya berselisih 7 cm. Sisi tegak yang lebih pendek adalah …

- [x] 5 cm
- [ ] 6 cm
- [ ] 7 cm
- [ ] 12 cm

Petunjuk: Pakai Pythagoras: $x^2 + (x + 7)^2 = 13^2$.
Pembahasan: $2x^2 + 14x - 120 = 0$, atau $x^2 + 7x - 60 = 0$. Jadi $(x + 12)(x - 5) = 0$ dan $x = 5$.
:::

:::cek
Lama mengisi sebuah tangki, dalam jam, adalah akar persamaan yang nilainya 2,5 dan $-6$. Jawaban yang tepat adalah …

- [ ] 2 jam 5 menit
- [x] 2 jam 30 menit
- [ ] 2 jam 50 menit
- [ ] 6 jam

Petunjuk: Buang akar yang tidak mungkin, lalu ubah 0,5 jam menjadi menit.
Pembahasan: Waktu tidak mungkin negatif, jadi 2,5 jam. Setengah jam adalah 30 menit.
:::
