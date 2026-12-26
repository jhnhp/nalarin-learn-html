---
judul: Percepatan, Arah dan Tandanya
soal: 4 | 3, 8 | 8
ringkas: Lift yang naik sambil melambat punya percepatan ke bawah. Tanda minus di percepatan menunjukkan arah, bukan berarti melambat.
pola: sains
sampul: gambar/lift.webp
skrip: kinematika
---

## Masalah | Lift hampir sampai

![Lift kaca di dalam gedung dengan dua penumpang dan panah hijau ke atas di puncaknya](gambar/lift.webp)

Lift ini sedang naik. Lantai tujuannya sudah dekat, jadi geraknya makin pelan.

:::tebak arah-lift
Ke mana arah percepatan lift itu?
- Ke atas, karena liftnya sedang naik
- * Ke bawah
- Tidak ada, karena liftnya hampir berhenti
terbukti: Kecepatannya ke atas tetapi makin kecil, jadi perubahannya ke bawah.
meleset: Percepatannya ke bawah. Arah percepatan mengikuti perubahan kecepatannya, bukan arah geraknya.
:::

## Simulasi | Empat gabungan arah

:::alat tanda Troli selama 4 detik
Ke kanan bernilai positif, ke kiri negatif.
misi: cepat | Buat troli makin cepat, padahal percepatannya negatif
misi: lambat | Buat troli melambat, padahal percepatannya positif
misi: balik | Buat troli berbalik arah tepat setelah 2 detik
:::

## Konsep dan contoh | Percepatan adalah perubahan kecepatan

:::rumus Percepatan
$$\vec{a} = \frac{\Delta\vec{v}}{\Delta t} = \frac{\vec{v}_2 - \vec{v}_1}{t_2 - t_1}$$
- $\Delta\vec{v}$: kecepatan akhir dikurangi kecepatan awal (m/s)
- $\vec{a}$: percepatan (m/s²)
:::

:::svg gambar/tanda-percepatan.svg
Yang menentukan makin cepat atau melambat adalah arah keduanya, bukan tanda minusnya.
:::

:::bertahap
### Lift berhenti
Lift naik 3 m/s, lalu berhenti dalam 1,5 s. Berapa percepatannya?
1. Ke atas dianggap positif, jadi $v_1 = 3$ m/s dan $v_2 = 0$.
2. $a = \frac{0 - 3}{1,5} = -2$ m/s². Tanda minus berarti arahnya ke bawah.
### Bola tenis dipukul balik
Bola datang ke kiri 20 m/s, jadi $v_1 = -20$ m/s. Raket memukulnya ke kanan 25 m/s dalam 0,005 s.
1. Perubahan kecepatannya $25 - (-20) =$ [[45]] m/s.
2. Percepatannya [[9.000]] m/s² ke kanan.
### Percepatan sesaat
Percepatan sesaat adalah turunan kecepatan, $a = \frac{dv}{dt}$. Kecepatan sebuah kereta mainan $v = 2t^2 - 3t + 5$ dalam m/s. Berapa percepatannya saat $t = 3$ s?
jawab: 9
satuan: m/s²
keliru: 14 | Itu kecepatannya. Turunkan dulu rumusnya.
keliru: 12 | Suku $-3t$ juga punya turunan, yaitu $-3$.
bahas: $a = 4t - 3$. Saat $t = 3$ s nilainya $4 \times 3 - 3 = 9$ m/s².
:::

### Membalik turunan

Kalau yang diketahui percepatannya, jalannya dibalik: pangkat naik satu, lalu dibagi pangkat barunya. Cara ini disebut **integral**.

:::svg gambar/turunan-integral.svg
Contohnya memakai kecepatan awal 5 m/s dan posisi awal 1 m.
:::

:::contoh Dari percepatan kembali ke posisi
Percepatan sebuah roket mainan $a = 12t - 6$. Saat $t = 0$ kecepatannya 5 m/s dan posisinya 1 m, seperti di gambar. Di mana roket itu saat $t = 2$ s?

1. Naikkan pangkatnya: $v = 6t^2 - 6t + 5$. Angka 5 adalah kecepatan awalnya.
2. Sekali lagi: $x = 2t^3 - 3t^2 + 5t + 1$. Angka 1 adalah posisi awalnya.
3. Saat $t = 2$ s, posisinya $2 \times 8 - 3 \times 4 + 5 \times 2 + 1 = 15$ m.

Jawaban: 15 m dari titik acuan.
:::

## Di dunia nyata | Percepatan terasa di badan

:::nyata
### Ringan sesaat di lift
ikon: timbangan
Saat lift yang naik mulai melambat, percepatannya ke bawah. Lantai tidak perlu menekan sekuat biasanya, jadi badanmu terasa ringan.
### Layar HP yang ikut berputar
ikon: penggaris
Di dalam HP ada sensor percepatan. Dari sensor itu, HP tahu mana arah ke bawah, lalu memutar tampilannya.
:::

## Cek | Uji pemahamanmu

:::cek
Arah kanan dianggap positif. Sebuah mobil bergerak ke kiri dan sedang mengerem. Tanda percepatannya …

- [ ] negatif, karena mobil bergerak ke kiri
- [x] positif, karena arahnya berlawanan dengan geraknya
- [ ] negatif, karena mobil melambat
- [ ] nol, karena mobil akan berhenti

Petunjuk: Percepatan mobil yang mengerem selalu melawan geraknya.
Pembahasan: Geraknya ke kiri dan makin pelan, jadi percepatannya ke kanan. Kanan dianggap positif, jadi tandanya positif.
:::

:::cek
Kecepatan sebuah perahu berubah dari $-6$ m/s menjadi $-14$ m/s dalam 4 s. Pernyataan yang benar adalah …

- [ ] Percepatannya $2$ m/s², dan perahu makin cepat
- [ ] Percepatannya $-2$ m/s², dan perahu melambat
- [x] Percepatannya $-2$ m/s², dan perahu makin cepat
- [ ] Percepatannya $-5$ m/s², dan perahu makin cepat

Petunjuk: Hitung perubahannya, lalu bandingkan arah kecepatan dan percepatannya.
Pembahasan: $\frac{-14 - (-6)}{4} = -2$ m/s². Kecepatan dan percepatannya sama-sama negatif, jadi searah dan perahu makin cepat.
:::

:::cek
Percepatan sebuah gerobak $a = 4t$ dalam m/s². Kecepatan awalnya 3 m/s. Kecepatannya saat $t = 3$ s adalah …

- [ ] 12 m/s
- [ ] 15 m/s
- [ ] 18 m/s
- [x] 21 m/s

Petunjuk: Cari rumus kecepatan yang turunannya $4t$, lalu tambahkan kecepatan awalnya.
Pembahasan: $v = 2t^2 + 3$. Saat $t = 3$ s nilainya $2 \times 3^2 + 3 = 21$ m/s.
:::
