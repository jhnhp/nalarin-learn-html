---
judul: Gerak Melingkar Berubah Beraturan
soal: | 15 | 15, 16
ringkas: Gasing melambat dengan aturan yang sama seperti mobil yang mengerem. Jaraknya diganti sudut, dan kecepatannya diganti kecepatan sudut.
pola: sains
sampul: gambar/gasing.webp
skrip: kinematika
---

## Masalah | Gasing yang makin pelan

![Gasing kayu berputar di halaman tanah. Dua anak berjongkok memperhatikannya, dan tali pelontarnya tergeletak di dekat mereka](gambar/gasing.webp)

Setelah dilepas dari talinya, gasing berputar makin pelan sampai berhenti.

:::tebak gasing-dua-kali
Kecepatan putar awalnya dibuat dua kali, perlambatannya tetap. Banyak putaran sampai berhenti menjadi …
- tetap sama
- 2 kali
- * 4 kali
terbukti: Berhentinya dua kali lebih lama, dan rata-rata putarannya dua kali lebih cepat. Jadi 4 kali.
meleset: Berhentinya dua kali lebih lama, dan rata-rata putarannya dua kali lebih cepat. Jadi 4 kali, seperti jarak pengereman mobil.
:::

## Simulasi | Putar sampai berhenti

:::alat gasing Gasing yang melambat
Luas daerah jingga adalah sudut yang ditempuhnya.
misi: lima | Buat gasing berhenti setelah 5 s
misi: luas | Buat gasing menempuh 36 rad
misi: empat | Gandakan kecepatan awalnya, tanpa mengubah perlambatannya
:::

## Konsep dan contoh | Rumus lama, huruf baru

Geraknya disebut **gerak melingkar berubah beraturan** (GMBB). Semua rumus [GLBB](#glbb-dan-grafik-v-t) tetap berlaku, hanya hurufnya yang berganti.

| Gerak lurus | Gerak melingkar |
|---|---|
| $v = v_0 + at$ | $\omega = \omega_0 + \alpha t$ |
| $\Delta x = v_0t + \frac12at^2$ | $\theta = \omega_0t + \frac12\alpha t^2$ |
| $v^2 = v_0^2 + 2a\,\Delta x$ | $\omega^2 = \omega_0^2 + 2\alpha\theta$ |

$\alpha$ adalah percepatan sudut dalam rad/s². Kalau putarannya melambat, tandanya negatif.

:::svg gambar/percepatan-total.svg
Titik di tepi roda yang makin cepat punya dua percepatan sekaligus.
:::

:::rumus Percepatan di tepi roda
$$a_t = \alpha r$$
$$a_s = \omega^2 r$$
$$a = \sqrt{a_t^2 + a_s^2}$$
- $a_t$ (tangensial) mengubah kelajuannya, $a_s$ mengubah arahnya
:::

:::bertahap
### Kipas angin dimatikan
Kipas berputar 40 rad/s, lalu melambat 8 rad/s² sampai berhenti.
1. Berhenti setelah $\frac{40}{8} = 5$ s.
2. Sudut yang ditempuhnya $\frac12 \times 40 \times 5 = 100$ rad.
3. Satu putaran $2\pi$ rad, jadi $\frac{100}{2\pi} \approx 15,9$ putaran.
### Titik di tepi roda
Roda berjari-jari 0,5 m berputar 4 rad/s dan sedang dipercepat 12 rad/s².
1. Percepatan tangensialnya $12 \times 0,5 =$ [[6]] m/s².
2. Percepatan sentripetalnya $4^2 \times 0,5 =$ [[8]] m/s².
3. Percepatan totalnya $\sqrt{6^2 + 8^2} =$ [[10]] m/s².
### Mata bor
Mata bor berputar 1.200 kali per menit. Setelah dimatikan, mata bor berhenti dalam 5 s dengan perlambatan tetap. Berapa putaran yang masih ditempuhnya?
jawab: 50
satuan: putaran
keliru: 100 | Itu kalau putarannya tidak melambat. Rata-ratanya hanya setengahnya.
keliru: 3000 | Putarannya masih per menit. Ubah ke per detik dulu.
bahas: Awalnya $\frac{1.200}{60} = 20$ putaran per detik, jadi rata-ratanya 10 putaran per detik. Selama 5 s, mata bor berputar $10 \times 5 = 50$ kali.
:::

## Di dunia nyata | Menunggu putarannya habis

:::nyata
### Tabung pengering
ikon: putaran
Saat mesin cuci selesai memeras, tabungnya masih berputar sambil melambat. Tunggu sampai benar-benar berhenti sebelum memasukkan tangan.
:::

## Cek | Uji pemahamanmu

:::cek
Roda yang mula-mula diam dipercepat 4 rad/s² selama 5 s. Sudut yang ditempuhnya adalah …

- [ ] 10 rad
- [ ] 20 rad
- [x] 50 rad
- [ ] 100 rad

Petunjuk: Kecepatan sudut awalnya nol.
Pembahasan: $\theta = \frac12 \times 4 \times 5^2 = 50$ rad.
:::

:::cek
Bola di ujung tali diputar makin cepat. Percepatan totalnya mengarah …

- [ ] tepat ke pusat
- [x] condong ke depan dari arah pusat
- [ ] tepat searah kecepatannya
- [ ] menjauhi pusat

Petunjuk: Gabungkan arah $a_s$ dan $a_t$.
Pembahasan: $a_s$ ke pusat dan $a_t$ searah kecepatannya. Gabungan keduanya ada di antara kedua arah itu.
:::

:::cek
Baling-baling dari keadaan diam dipercepat 2,5 rad/s². Setelah menempuh 5 rad, kecepatan sudutnya …

- [ ] 2,5 rad/s
- [ ] 12,5 rad/s
- [ ] 25 rad/s
- [x] 5 rad/s

Petunjuk: Pakai rumus yang tidak memuat waktu.
Pembahasan: $\omega^2 = 2 \times 2,5 \times 5 = 25$, jadi kecepatan sudutnya $\sqrt{25} = 5$ rad/s.
:::
