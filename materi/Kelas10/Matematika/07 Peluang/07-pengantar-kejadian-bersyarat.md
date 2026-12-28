---
judul: Tanpa Dikembalikan
soal: 14
ringkas: Setelah satu bola diambil, isi stoplesnya berubah. Peluang berikutnya ikut berubah.
pola: matematika
sampul: gambar/stoples-bola.webp
skrip: peluang
---

## Teka-teki | Bola kedua

![Stoples kaca berisi enam bola merah dan empat bola kuning](gambar/stoples-bola.webp)

Stoples ini berisi 6 bola merah dan 4 bola kuning. Kamu mengambil satu bola merah dan tidak mengembalikannya.

:::tebak bola-kedua
Peluang mengambil bola merah lagi menjadi …
- tetap $\frac{6}{10}$
- * lebih kecil dari $\frac{6}{10}$
- lebih besar dari $\frac{6}{10}$
terbukti: Yang tersisa 5 bola merah dari 9 bola.
meleset: Lebih kecil. Yang tersisa 5 bola merah dari 9 bola, kira-kira 0,56.
:::

## Cari polanya | Ambil satu per satu

:::alat kantong Enam merah, empat kuning
misi: duamerah | Tanpa mengembalikan, ambil dua bola merah berturut-turut
misi: setengah | Tanpa mengembalikan, buat peluang merah berikutnya tepat $\frac12$
misi: tetap | Ulangi dua pengambilan dengan dikembalikan. Apa yang berbeda?
:::

## Kenapa begitu | Pembaginya ikut berkurang

Kalau bolanya tidak dikembalikan, jumlah semua bola berkurang satu. Pembilangnya juga berkurang kalau warna yang diambil sama. Jadi pengambilan kedua bergantung pada hasil pengambilan pertama.

:::svg gambar/pohon-bola.svg
Kalikan sepanjang cabang. Jumlah keempat hasilnya 1.
:::

## Rumus dan syaratnya | Peluang bersyarat

:::rumus Kejadian yang tidak saling bebas
$$P(A \cap B) = P(A) \times P(B \mid A)$$

$P(B \mid A)$ dibaca "peluang $B$ kalau $A$ sudah terjadi".
:::

Kalau $A$ dan $B$ saling bebas, $P(B \mid A)$ sama dengan $P(B)$, dan rumusnya kembali seperti pelajaran sebelumnya.

## Contoh bertahap | Ikuti cabangnya

:::bertahap
### Dua bola merah
Dari 6 merah dan 4 kuning, dua bola diambil tanpa dikembalikan.
1. Bola pertama merah: $\frac{6}{10}$.
2. Tersisa 5 merah dari 9 bola: $\frac59$.
3. $\frac{6}{10} \times \frac59 = \frac{30}{90} = \frac13$
### Merah, lalu kuning
Stoplesnya sama. Berapa peluang bola pertama merah dan bola kedua kuning?
1. Bola pertama merah: $\frac{6}{10}$.
2. Kuningnya masih 4 dari [[9]] bola.
3. Hasil kalinya [[24]] dari 90.
4. Disederhanakan menjadi 4 dari [[15]].
### Ketua dan wakil
Dari 3 siswa putri dan 2 siswa putra dipilih acak satu ketua, lalu satu wakil. Berapa peluang keduanya putri?
jawab: 0,3|3/10|6/20
keliru: 0,36 | Orang yang sama tidak bisa menjadi ketua sekaligus wakil.
keliru: 0,6 | Itu baru peluang ketuanya putri.
bahas: $\frac35 \times \frac24 = \frac{6}{20} = 0,3$
:::

## Jebakan umum | Lupa mengubah pecahan kedua

:::jebakan
### Pembaginya tetap 10
salah: $\frac{6}{10} \times \frac{6}{10}$
benar: $\frac{6}{10} \times \frac59$
Yang pertama hanya benar kalau bolanya dikembalikan.
### "Diambil sekaligus" dikira berbeda
salah: Mengambil dua bola sekaligus tidak bisa dihitung satu per satu
benar: Hitungannya sama dengan mengambil satu per satu tanpa dikembalikan
:::

## Cek | Uji pemahamanmu

:::cek
Kotak berisi 7 pensil biru dan 3 pensil hitam. Dua pensil diambil tanpa dikembalikan. Peluang keduanya hitam adalah …

- [ ] $\frac{9}{100}$
- [ ] $\frac{3}{10}$
- [x] $\frac{1}{15}$
- [ ] $\frac{2}{9}$

Petunjuk: Setelah satu pensil hitam diambil, tersisa 2 dari 9.
Pembahasan: $\frac{3}{10} \times \frac29 = \frac{6}{90} = \frac{1}{15}$. Jawaban $\frac{9}{100}$ kalau pensilnya dikembalikan.
:::

:::cek
Dua kartu diambil dari 52 kartu tanpa dikembalikan. Kartu pertama hati. Peluang kartu kedua juga hati adalah …

- [ ] $\frac{13}{52}$
- [ ] $\frac{13}{51}$
- [ ] $\frac{12}{52}$
- [x] $\frac{12}{51}$

Petunjuk: Berapa kartu hati dan berapa kartu seluruhnya yang tersisa?
Pembahasan: Kartu hati tinggal 12 dan semua kartu tinggal 51.
:::

:::cek
Dari 5 lampu, 2 rusak. Dua lampu diambil tanpa dikembalikan. Peluang keduanya baik adalah …

- [ ] $\frac{9}{25}$
- [x] $\frac{3}{10}$
- [ ] $\frac{3}{5}$
- [ ] $\frac{1}{10}$

Petunjuk: Yang baik ada 3 dari 5.
Pembahasan: $\frac35 \times \frac24 = \frac{6}{20} = \frac{3}{10}$. Jawaban $\frac{1}{10}$ adalah peluang keduanya rusak.
:::
