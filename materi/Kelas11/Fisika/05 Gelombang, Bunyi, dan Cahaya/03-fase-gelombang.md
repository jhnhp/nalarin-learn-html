---
judul: Fase dan Beda Fase
soal: 8 | 8
ringkas: Kapan dua perahu naik bersamaan, dan kapan yang satu naik saat yang lain turun?
pola: sains
sampul: gambar/dua-perahu.webp
skrip: gelombang
---

## Masalah | Naik di sini, turun di sana

![Dua perahu nelayan di ombak yang sama, yang merah di puncak dan yang hijau di lembah](gambar/dua-perahu.webp)

Ombaknya sama, tetapi perahu merah sedang di puncak dan perahu hijau di lembah.

:::tanya
Sejauh apa jarak kedua perahu supaya mereka naik-turun bersamaan?
:::

## Tebak dulu | Satu panjang gelombang

:::tebak perahu
Perahu hijau pindah, sehingga jaraknya tepat satu panjang gelombang dari perahu merah. Ketika perahu merah di puncak, perahu hijau …
- di lembah
- * juga di puncak
- di tengah-tengah
terbukti: Setiap satu panjang gelombang, bentuk ombaknya terulang. Coba di alat berikut.
meleset: Perahu hijau juga di puncak, karena bentuk ombak terulang setiap satu panjang gelombang.
:::

## Simulasi | Atur jaraknya

:::alat dua-perahu Dua perahu
Jarum di atas perahu berputar satu kali setiap perahunya naik-turun satu kali.
misi: sefase | Cari jarak yang membuat kedua jarum selalu searah
misi: lawan | Cari jarak yang membuat kedua jarum selalu berlawanan arah
misi: lain | Ubah panjang gelombangnya, lalu buat kedua perahu bersamaan lagi
:::

## Konsep dan contoh | Menghitung putaran jarum

**Fase** menghitung berapa ayunan yang sudah dijalani satu titik. Satu putaran jarum berarti fasenya bertambah 1.

:::rumus Fase dan beda fase
$$\varphi = \dfrac{t}{T} - \dfrac{x}{\lambda}$$
$$\Delta\varphi = \dfrac{\Delta x}{\lambda}$$
$x$ jarak titik dari sumber, dan $\Delta x$ jarak kedua titik.
:::

:::svg gambar/titik-fase.svg
Titik C selalu bergerak sama dengan A. Titik B dan D selalu kebalikannya.
:::

| Beda fase | Kedua titik |
|---|---|
| 0, 1, 2, 3, … | **sefase** |
| ½, 1½, 2½, … | **berlawanan fase** |

:::contoh Dua pelampung di dekat pantai
Dua pelampung berjarak 130 m. Laju ombaknya 6,5 m/s dan frekuensinya 0,125 Hz. Apakah keduanya naik bersamaan?

1. $\lambda = \dfrac{v}{f} = \dfrac{6,5}{0,125} = 52$ m
2. $\Delta\varphi = \dfrac{\Delta x}{\lambda} = \dfrac{130}{52} = 2,5$

Jawaban: tidak. Beda fasenya 2,5, jadi keduanya berlawanan fase
:::

Fase bisa juga ditulis sebagai sudut. Satu putaran sama dengan $2\pi$ rad, jadi **sudut fase** $\theta = 2\pi\varphi$.

:::info Catatan buku
Halaman 122 menulis syarat sefase sebagai 0, $\lambda$, $2\lambda$. Itu **beda jaraknya**. Beda fasenya bilangan tanpa satuan: 0, 1, 2. Rumus $\varphi_B - \varphi_B$ di halaman yang sama seharusnya $\varphi_B - \varphi_A$.
:::

## Di dunia nyata | Beda fase di sekitarmu

:::nyata
### Kapal di antara dua puncak
ikon: gelombang
Kalau panjang gelombangnya [sama dengan panjang kapal](https://en.wikipedia.org/wiki/Hogging_and_sagging), haluan dan buritannya terangkat bersamaan. Tengahnya berada di lembah, sehingga badan kapal melengkung ke bawah.
### Dua telinga
ikon: otak
Bunyi dari samping tiba di kedua telinga dengan fase yang berbeda. Untuk [nada rendah](https://en.wikipedia.org/wiki/Sound_localization), otakmu memakai beda fase itu untuk menebak arah bunyi.
:::

## Cek | Uji pemahamanmu

:::cek
Dua gabus mengapung sejauh 84 cm di riak yang panjang gelombangnya 28 cm. Kedua gabus itu …

- [ ] berlawanan fase, karena jaraknya lebih dari satu gelombang
- [x] sefase, karena jaraknya tepat tiga gelombang
- [ ] sefase, karena airnya sama
- [ ] berbeda fase seperempat ayunan

Petunjuk: Bagi jaraknya dengan panjang gelombang.
Pembahasan: $\dfrac{84}{28} = 3$, bilangan bulat. Keduanya naik-turun bersamaan.
:::

:::cek
Panjang gelombang di sebuah tali 1,2 m. Jarak terdekat antara dua titik yang selalu berlawanan fase adalah …

- [ ] 0,3 m
- [ ] 1,2 m
- [ ] 2,4 m
- [x] 0,6 m

Petunjuk: Berlawanan fase berarti beda fasenya ½, 1½, 2½, dan seterusnya.
Pembahasan: Beda fase terkecilnya ½, jadi jaraknya $\dfrac{1}{2} \times 1,2 = 0,6$ m.
:::

:::cek
Beda fase dua perahu 0,25. Ketika perahu pertama tepat di puncak, perahu kedua …

- [x] sejajar dengan permukaan air yang tenang
- [ ] di lembah
- [ ] juga di puncak
- [ ] diam dan tidak ikut bergetar

Petunjuk: Seperempat putaran dari arah atas, jarumnya menunjuk ke mana?
Pembahasan: Seperempat putaran dari atas membuat jarumnya mendatar. Perahunya tepat di ketinggian air tenang, dan sedang bergerak paling cepat.
:::
