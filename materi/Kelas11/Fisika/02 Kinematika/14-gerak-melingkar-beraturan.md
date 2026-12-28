---
judul: Gerak Melingkar Beraturan
soal: 6, 14 | 6 | 6, 14
ringkas: Dua kuda komidi putar berputar bersama, tetapi yang di tepi lebih kencang. Kelajuannya tetap, dan percepatannya selalu ke pusat.
pola: sains
sampul: gambar/komidi-putar.webp
skrip: kinematika
---

## Masalah | Dua kuda, satu putaran

![Komidi putar di taman bermain. Seorang anak menunggang kuda putih di dekat pusatnya, dan anak lain menunggang kuda kuning di tepi lantainya](gambar/komidi-putar.webp)

Kuda putih ada di dekat pusat, kuda kuning di tepi. Keduanya kembali ke tempat semula di saat yang sama.

:::tebak kuda-kencang
Kuda mana yang lebih kencang?
- Kuda putih, karena lintasannya pendek
- * Kuda kuning, karena lintasannya lebih panjang
- Sama kencang, karena berputar bersama
terbukti: Dalam waktu yang sama, kuda kuning menempuh lingkaran yang lebih panjang. Jadi kelajuannya lebih besar.
meleset: Waktu putarannya memang sama. Tetapi lingkaran kuda kuning lebih panjang, jadi kuda kuning yang lebih kencang.
:::

## Simulasi | Putar komidinya

:::alat korsel Komidi putar dari atas
Kuda putih selalu 2 m dari pusatnya. Angka di tabel dibulatkan.
misi: sekali | Putar sekali penuh, dan lihat kuda mana yang kembali lebih dulu
misi: dua | Buat kuda kuning dua kali lebih kencang daripada kuda putih
misi: empat | Jadikan percepatan kuda putih 4 kali semula
:::

## Konsep dan contoh | Sudutnya sama, kelajuannya berbeda

:::svg gambar/melingkar.svg
$\theta$ sudutnya, $s$ busur yang ditempuh, dan $r$ jarak dari pusatnya.
:::

:::definisi Radian
Sudut pada rumus gerak melingkar diukur dalam radian.
$$1 \text{ putaran} = 360^\circ = 2\pi \text{ rad}$$
:::

:::rumus Seberapa cepat berputarnya
$$f = \frac1T$$
$$\omega = 2\pi f$$
$$v = \omega r$$
- $T$: periode, waktu satu putaran (s)
- $f$: frekuensi, banyak putaran tiap detik (Hz)
- $\omega$: kecepatan sudut (rad/s), sama untuk semua titik
- $v$: kelajuan linear (m/s), makin besar di tepi
:::

Pada gerak melingkar beraturan (GMB), kelajuannya tetap, tetapi arah kecepatannya terus berbelok. Karena itu benda yang berputar selalu dipercepat ke arah pusatnya.

:::rumus Percepatan sentripetal
$$a_s = \frac{v^2}{r}$$
$$a_s = \omega^2 r$$
:::

:::bertahap
### Motor di tikungan
Motor melaju 54 km/jam di tikungan berjari-jari 50 m.
1. Kelajuannya $\frac{54.000}{3.600} = 15$ m/s.
2. Kecepatan sudutnya $\frac{15}{50} = 0,3$ rad/s.
3. Percepatannya $\frac{15^2}{50} = 4,5$ m/s², ke pusat tikungan.
### Kipas angin
Baling-baling kipas berputar 300 kali per menit.
1. Frekuensinya $\frac{300}{60} =$ [[5]] Hz.
2. Waktu satu putarannya $\frac15 =$ [[0,2]] s.
3. Kecepatan sudutnya $2\pi \times 5 =$ [[10]] $\pi$ rad/s.
### Kincir air
Kincir air berjari-jari 2,1 m berputar sekali setiap 6,6 s. Dengan $\pi \approx \frac{22}{7}$, berapa kelajuan ujung bilahnya?
jawab: 2
satuan: m/s
keliru: 1 | Keliling lingkaran $2\pi r$, bukan $\pi r$.
keliru: 13,2 | Itu keliling lintasannya dalam meter. Bagi dengan waktu satu putarannya.
bahas: Kelilingnya $2 \times \frac{22}{7} \times 2,1 = 13,2$ m, jadi kelajuannya $\frac{13,2}{6,6} = 2$ m/s.
:::

## Di dunia nyata | Kamu juga sedang berputar

:::nyata
### Berdiri di khatulistiwa
ikon: globe
Permukaan bumi di khatulistiwa bergerak kira-kira [1.670 km/jam](https://space.com/33527-how-fast-is-earth-moving.html). Kita tidak merasakannya, karena percepatan ke pusatnya hanya sekitar 0,03 m/s².
:::

## Cek | Uji pemahamanmu

:::cek
Mobil memutari bundaran dengan kelajuan tetap 30 km/jam. Percepatannya …

- [ ] nol, karena kelajuannya tetap
- [ ] ke depan, searah kecepatannya
- [ ] menjauhi pusat bundaran
- [x] ke pusat bundaran

Petunjuk: Apakah arah kecepatannya juga tetap?
Pembahasan: Arah kecepatannya terus berbelok ke dalam, jadi percepatannya mengarah ke pusat bundaran.
:::

:::cek
Jarum detik bergerak selama 20 detik. Sudut yang ditempuhnya adalah …

- [x] $\frac{2\pi}{3}$ rad
- [ ] $\frac{\pi}{3}$ rad
- [ ] $\frac{3\pi}{2}$ rad
- [ ] $20\pi$ rad

Petunjuk: Berapa bagian putaran yang ditempuhnya dalam 20 detik?
Pembahasan: $\frac{20}{60} = \frac13$ putaran, jadi sudutnya $\frac13 \times 2\pi = \frac{2\pi}{3}$ rad.
:::

:::cek
Dua anak duduk di komidi putar, 3 m dan 5 m dari pusatnya. Perbandingan percepatan sentripetal mereka adalah …

- [ ] 1 : 1
- [x] 3 : 5
- [ ] 5 : 3
- [ ] 9 : 25

Petunjuk: Besaran apa yang sama untuk kedua anak itu?
Pembahasan: Kecepatan sudutnya sama. Karena $a_s = \omega^2 r$, perbandingannya sama dengan perbandingan jaraknya, 3 : 5.
:::
