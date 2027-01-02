---
judul: Titik Potong Dua Garis
ringkas: Dua tempat sewa sepeda memasang tarif berbeda. Pada jam ke berapa biayanya sama? Jawabannya ada di pertemuan dua garis.
pola: matematika
sampul: gambar/buka-sewa-sepeda.webp
skrip: garis
---
## Teka-teki | Biru atau jingga?

![Tempat sewa dengan sepeda biru dan sepeda jingga](gambar/buka-sewa-sepeda.webp)

Contoh tarif: sepeda biru Rp6.000 per jam ditambah Rp2.000. Sepeda jingga Rp4.000 per jam ditambah Rp10.000.

:::tanya
Untuk sewa sebentar pilih yang mana? Kalau sewa seharian?
:::

## Cari polanya | Geser lama sewanya

:::alat dua-tarif Kapan sama mahal?
Lihat jarak kedua titik saat waktunya digeser.
misi: sama | Temukan lama sewa yang biayanya sama
misi: jingga | Temukan lama sewa yang lebih murah dengan sepeda jingga
:::

## Kenapa begitu | Satu titik, dua persamaan

Titik potong terletak di kedua garis. Jadi $x$ dan $y$-nya memenuhi kedua persamaan sekaligus. Di titik itu, ruas kanan keduanya pasti sama besar.

:::svg gambar/titik-potong.svg
Titik $(2, 3)$ cocok untuk kedua persamaan.
:::

## Rumus dan syaratnya | Samakan ruas kanannya

:::rumus Titik potong $y = m_1x + c_1$ dan $y = m_2x + c_2$
1. Samakan: $m_1x + c_1 = m_2x + c_2$.
2. Selesaikan untuk $x$.
3. Masukkan $x$ ke salah satu persamaan untuk mendapat $y$.

Titik potongnya hanya satu kalau $m_1 \ne m_2$.
:::

Kalau salah satu persamaan belum berbentuk $y = \dots$, ubah dulu atau gantikan $y$ langsung.

## Contoh bertahap | Dari melihat sampai bisa sendiri

:::bertahap
### Kedua ruas disamakan
Tentukan titik potong $y = 3x - 4$ dan $y = x + 6$.
1. $3x - 4 = x + 6$.
2. $2x = 10$, jadi $x = 5$.
3. $y = 5 + 6 = 11$.
4. Periksa di garis lain: $3 \times 5 - 4 = 11$. Titiknya $(5, 11)$.
### Gantikan $y$
Tentukan titik potong $y = 2x + 1$ dan $3x + y = 16$. Lengkapi.
1. Ganti $y$: $3x + 2x + 1 = 16$.
2. $5x =$ [[15]], jadi $x =$ [[3]]
3. $y = 2 \times 3 + 1 =$ [[7]]
### Giliranmu
Garis $y = -x + 9$ dan $y = \frac12 x + 3$ berpotongan. Berapa nilai $y$ di titik potongnya?
jawab: 5
keliru: 4 | Itu nilai $x$. Masukkan ke salah satu persamaan.
keliru: 13 | Periksa: $y = -4 + 9$.
keliru: 6 | Kumpulkan $x$: $1,5x = 6$.
bahas: $-x + 9 = \frac12 x + 3$, jadi $6 = 1,5x$ dan $x = 4$. Lalu $y = -4 + 9 = 5$.
:::

## Jebakan umum | Berhenti di $x$

:::jebakan
### Hanya menulis $x$
salah: Titik potong $y = 3x - 4$ dan $y = x + 6$ adalah 5
benar: Titik potong $y = 3x - 4$ dan $y = x + 6$ adalah $(5, 11)$
Sebuah titik butuh dua bilangan.
### Hanya memeriksa satu garis
salah: $(1, 7)$ titik potongnya, karena cocok dengan $y = x + 6$
benar: $(1, 7)$ bukan titik potongnya, karena $3 \times 1 - 4 = -1$
Titik potong harus memenuhi kedua persamaan.
:::

## Cek | Uji pemahamanmu

:::cek
Titik potong garis $y = 4x - 1$ dan $y = 2x + 5$ adalah …

- [x] $(3, 11)$
- [ ] $(2, 7)$
- [ ] $(3, 5)$
- [ ] $(1, 7)$

Petunjuk: Samakan kedua ruas kanannya.
Pembahasan: $4x - 1 = 2x + 5$, jadi $2x = 6$ dan $x = 3$. Lalu $y = 4 \times 3 - 1 = 11$.
:::

:::cek
Garis $y = 2x + 3$ dan $4x - 2y = 1$ …

- [ ] berpotongan di satu titik
- [ ] berimpit
- [ ] tegak lurus
- [x] tidak punya titik potong

Petunjuk: Bandingkan kemiringan keduanya.
Pembahasan: $4x - 2y = 1$ menjadi $y = 2x - \frac12$. Kemiringannya sama dan $c$-nya berbeda, jadi keduanya sejajar.
:::

:::cek
Titik potong garis $y = 9 - x$ dan $y = 2x$ adalah …

- [ ] $(6, 3)$
- [ ] $(9, 18)$
- [x] $(3, 6)$
- [ ] $(3, 9)$

Petunjuk: Samakan kedua ruas kanannya.
Pembahasan: $9 - x = 2x$, jadi $x = 3$ dan $y = 6$. Titik $(6, 3)$ tertukar urutannya.
:::
