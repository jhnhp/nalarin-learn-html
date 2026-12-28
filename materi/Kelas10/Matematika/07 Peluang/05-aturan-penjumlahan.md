---
judul: "Atau": Menjumlahkan Peluang
soal: 6, 7, 9
ringkas: Dua peluang boleh langsung dijumlahkan, asalkan tidak ada hasil yang terhitung dua kali.
pola: matematika
sampul: gambar/kartu-remi.webp
skrip: peluang
lama: aturan-penjumlahan-saling-lepas, aturan-penjumlahan-tidak-saling-lepas
---

## Teka-teki | King, atau kartu merah?

![Tujuh kartu remi yang dikembangkan di meja hijau, dan setumpuk kartu di sebelahnya](gambar/kartu-remi.webp)

Dari 52 kartu, ada 4 kartu King dan 26 kartu merah. Satu kartu diambil secara acak.

:::tebak king-merah
Berapa kartu yang memenuhi "King atau merah"?
- 30
- * 28
- 26
terbukti: Dua King berwarna merah, jadi jangan dihitung dua kali.
meleset: Ada 28. Kalau 4 dan 26 langsung dijumlahkan, dua King merah terhitung dua kali.
:::

## Cari polanya | Pilih dua kejadian

:::alat kartu Lima puluh dua kartu
Biru hanya A, jingga hanya B, hijau keduanya. "Bergambar" berarti J, Q, dan K.
misi: lepas | Cari dua kejadian yang tidak punya kartu bersama
misi: duadelapan | Cari pasangan yang gabungannya 28 kartu
misi: duadua | Cari pasangan yang gabungannya 22 kartu
:::

## Kenapa begitu | Bertumpuk atau terpisah

Kalau satu kartu bisa memenuhi $A$ dan $B$ sekaligus, kartu itu ikut dihitung di kedua peluang. Karena itu irisannya dikurangi sekali.

Kalau keduanya tidak mungkin terjadi bersamaan, irisannya kosong. Kejadian seperti ini disebut **saling lepas**.

:::svg gambar/saling-lepas.svg
Kiri: saling lepas. Kanan: tidak saling lepas.
:::

## Rumus dan syaratnya | Satu aturan untuk keduanya

:::rumus Aturan penjumlahan
$$P(A \cup B) = P(A) + P(B) - P(A \cap B)$$

Kalau saling lepas, $P(A \cap B) = 0$, jadi tinggal dijumlahkan.
:::

Sebelum menjumlahkan, tanyakan: adakah satu hasil yang memenuhi keduanya?

## Contoh bertahap | Periksa irisannya dulu

:::bertahap
### Saling lepas
Dua dadu dilempar. Berapa peluang jumlahnya 3 atau 11?
1. Jumlahnya tidak mungkin 3 sekaligus 11, jadi saling lepas.
2. $P(3) = \frac{2}{36}$ dan $P(11) = \frac{2}{36}$.
3. Peluangnya $\frac{2}{36} + \frac{2}{36} = \frac{4}{36} = \frac19$.
### Tidak saling lepas
Satu kartu diambil. Berapa peluang King atau merah?
1. King yang merah ada [[2]].
2. Yang memenuhi $4 + 26 - 2 =$ [[28]] kartu.
3. Peluangnya $\frac{28}{52}$, atau [[7]] dari 13.
### Coba sendiri
Dua dadu dilempar. Dari 36 pasangan, berapa yang jumlahnya 10 atau kedua matanya sama?
jawab: 8
satuan: pasangan
keliru: 9 | Pasangan (5, 5) terhitung dua kali.
keliru: 3 | Itu baru yang jumlahnya 10.
bahas: Jumlah 10 ada 3 cara, dobel ada 6 cara, dan (5, 5) masuk keduanya. Jadi $3 + 6 - 1 = 8$ pasangan.
:::

## Jebakan umum | Terburu-buru menjumlahkan

:::jebakan
### Langsung dijumlahkan
salah: $P(\text{King atau merah}) = \frac{30}{52}$
benar: $P(\text{King atau merah}) = \frac{28}{52}$
### Peluang yang lebih dari 1
salah: $P(A) = 0,7$ dan $P(B) = 0,5$, jadi $P(A \cup B) = 1,2$
benar: Pasti ada irisannya, karena peluang tidak pernah lebih dari 1
:::

## Cek | Uji pemahamanmu

:::cek
Satu dadu dilempar. Pasangan kejadian yang saling lepas adalah …

- [ ] angka ganjil dan angka prima
- [ ] angka lebih dari 2 dan angka genap
- [ ] angka kurang dari 4 dan angka 1
- [x] angka kurang dari 3 dan angka lebih dari 4

Petunjuk: Cari pasangan yang tidak punya hasil bersama.
Pembahasan: Kurang dari 3 adalah 1 dan 2, lebih dari 4 adalah 5 dan 6. Tidak ada yang sama. Pasangan lain punya hasil bersama, misalnya 3 ganjil dan prima.
:::

:::cek
Diketahui $P(A) = 0,5$, $P(B) = 0,4$, dan $P(A \cap B) = 0,15$. Nilai $P(A \cup B)$ adalah …

- [x] 0,75
- [ ] 0,9
- [ ] 1,05
- [ ] 0,2

Petunjuk: Kurangi irisannya sekali.
Pembahasan: $0,5 + 0,4 - 0,15 = 0,75$. Jawaban 0,2 adalah hasil kalinya.
:::

:::cek
Satu kartu diambil dari 52 kartu remi. Peluang terambil sekop atau kartu bergambar (J, Q, K) adalah …

- [ ] $\frac{25}{52}$
- [ ] $\frac{3}{52}$
- [x] $\frac{11}{26}$
- [ ] $\frac14$

Petunjuk: Ada tiga kartu bergambar yang sekop.
Pembahasan: $13 + 12 - 3 = 22$ kartu, jadi peluangnya $\frac{22}{52} = \frac{11}{26}$.
:::
