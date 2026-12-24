---
judul: Sedotan dan Pompa Isap
soal: 17, 18
ringkas: Sedotan tidak menarik minuman. Karena itu, ada tinggi yang tidak bisa dilewati, sekuat apa pun isapannya.
pola: sains
sampul: gambar/sedotan-balkon.webp
skrip: statis
---

## Masalah | Sedotan 12 meter

![Dilihat dari atas, anak di balkon lantai empat menyedot lewat sedotan bergaris yang sangat panjang dari gelas di meja halaman](gambar/sedotan-balkon.webp)

Gelas tehnya di halaman, mulutnya di balkon lantai empat. Sedotannya 12 m dan tidak bocor.

:::tanya
Kalau isapannya sekuat mungkin, apakah tehnya sampai ke mulut?
:::

## Tebak dulu | Siapa yang menaikkan minuman?

:::tebak isap
Saat kamu minum dengan sedotan, apa yang membuat minumannya naik?
- Isapan mulut menarik minumannya ke atas
- * Udara di luar mendorong minumannya ke atas
- Minuman merambat di dinding sedotan
terbukti: Mulutmu hanya mengurangi tekanan udara di dalam sedotan. Udara luar yang menekan permukaan minuman lalu mendorongnya naik.
meleset: Yang mendorong udara di luar. Mulutmu hanya mengurangi tekanan udara di dalam sedotan, lalu udara luar yang menekan permukaan minuman mendorongnya naik.
:::

## Simulasi | Minum dari lantai empat

:::alat sedotan Sedotan setinggi gedung
Turunkan tekanan di mulut, lalu lihat setinggi apa minumannya terdorong.
misi: tiga | Naikkan air setinggi 3 m
misi: hampa | Isap air sampai mulutnya hampa. Di mana airnya berhenti?
misi: dua | Coba air dan madu dengan tekanan mulut yang sama
:::

## Konsep dan contoh | Selisih tekanan menahan minuman

:::svg gambar/sedotan.svg
Di permukaan minuman, tekanan dari luar sama dengan tekanan dari kolom di dalam sedotan ditambah sisa udara di atasnya.
:::

:::rumus Tinggi minuman di sedotan
$$h = \frac{\Delta p}{\rho g}$$

$\Delta p = p_0 - p$ selisih tekanan udara luar dan tekanan di dalam sedotan. Selisih terbesarnya $p_0$, yaitu saat bagian dalamnya hampa.
:::

Untuk air, batas itu $\frac{100.000}{1.000 \times 10} = 10$ m. Jadi teh tidak akan sampai ke lantai empat.

:::contoh Pompa isap di pegunungan
Di sebuah desa di ketinggian 2.000 m, tekanan udaranya 79.500 Pa. Secara teori, paling dalam berapa meter air sumur yang masih bisa diisap pompa dari permukaan tanah?

1. Pompa paling kuat hanya bisa membuat pipanya hampa, jadi $\Delta p = 79.500$ Pa.
2. $h = \frac{79.500}{1.000 \times 10} = 7,95$ m.

Jawaban: 7,95 m, padahal di pantai batasnya sekitar 10 m
:::

:::bertahap
### Teh setinggi 20 cm
Berapa selisih tekanan yang dibutuhkan supaya teh naik 20 cm? Massa jenis teh 1.000 kg/m³.
1. Tekanan kolom tehnya $\rho g h = 1.000 \times 10 \times 0,2 = 2.000$ Pa.
2. Selisih tekanannya harus sama besar, yaitu 2.000 Pa.
### Sirup kental
Sirup bermassa jenis 1.300 kg/m³ naik 10 cm.
1. Selisih tekanannya $1.300 \times 10 \times 0,1 =$ [[1.300]] Pa.
2. Tekanan di mulut $100.000 - 1.300 =$ [[98.700]] Pa.
### Pipa pengisap
Pompa menurunkan tekanan di dalam pipa menjadi 25.000 Pa. Udara luar 100.000 Pa. Berapa meter air naik di pipanya?
jawab: 7,5
satuan: m
keliru: 2,5 | Itu memakai tekanan sisa di dalam pipa. Yang mendorong air adalah selisihnya.
keliru: 12,5 | Kedua tekanan itu berlawanan arah, jadi dikurangkan.
bahas: Selisihnya $100.000 - 25.000 = 75.000$ Pa, jadi $h = \frac{75.000}{1.000 \times 10} = 7,5$ m.
:::

## Di dunia nyata | Mendorong, bukan menarik

:::nyata
### Pompa celup
ikon: tetes
Pompa untuk sumur dalam dipasang di bawah air. Karena mendorong air dari bawah, pompa itu tidak dibatasi angka 10 meter.
### Gantungan kamar mandi
ikon: dorong
Saat mangkuk karetnya ditekan ke dinding, udara di dalamnya keluar. Udara luar lalu menahan karet itu tetap menempel.
:::

## Cek | Uji pemahamanmu

:::cek
Sedotanmu berlubang kecil di tengah, dan kamu jadi sulit minum. Penyebabnya …

- [ ] minumannya keluar lewat lubang itu
- [ ] sedotan yang berlubang menjadi lebih lemah
- [x] udara masuk, sehingga tekanan di dalam sedotan tidak turun
- [ ] minumannya menjadi lebih berat

Petunjuk: Apa yang harus turun supaya minuman terdorong naik?
Pembahasan: Minuman naik karena ada selisih tekanan. Udara yang masuk lewat lubang membuat tekanan di dalam sedotan kembali mendekati tekanan luar.
:::

:::cek
Dengan isapan yang sama, zat cair yang naik paling tinggi adalah yang …

- [ ] paling kental
- [ ] paling banyak isinya di gelas
- [ ] massa jenisnya paling besar
- [x] massa jenisnya paling kecil

Petunjuk: Lihat letak $\rho$ di rumusnya.
Pembahasan: $h = \frac{\Delta p}{\rho g}$, jadi makin kecil $\rho$, makin tinggi kolomnya. Banyaknya isi gelas tidak ada di rumus.
:::

:::cek
Seorang anak menurunkan tekanan di mulutnya sebesar 3.500 Pa. Air ($\rho = 1.000$ kg/m³) di sedotannya naik setinggi …

- [ ] 3,5 cm
- [x] 35 cm
- [ ] 3,5 m
- [ ] 9,65 m

Petunjuk: Pakai $h = \frac{\Delta p}{\rho g}$, lalu ubah ke cm.
Pembahasan: $h = \frac{3.500}{1.000 \times 10} = 0,35$ m, yaitu 35 cm.
:::
