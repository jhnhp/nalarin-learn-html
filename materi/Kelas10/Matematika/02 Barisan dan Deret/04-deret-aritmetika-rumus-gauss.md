---
judul: Deret Aritmetika
soal: 4, 9, 17, 18
ringkas: Menghitung kayu satu per satu itu lama. Balik tumpukannya, pasang di atas yang asli, dan jadilah persegi panjang.
pola: matematika
sampul: gambar/tumpukan-kayu.webp
skrip: barisan
---

## Teka-teki | Berapa batang kayunya?

![Tumpukan kayu gelondong: delapan batang di baris bawah, berkurang satu setiap baris, sampai tiga di atas](gambar/tumpukan-kayu.webp)

Baris bawahnya 8 batang, lalu 7, 6, 5, 4, dan 3.

:::tanya
Bagaimana menghitung semuanya tanpa menjumlahkan satu per satu?
:::

## Cari polanya | Pasangkan dengan kebalikannya

:::alat pasang Biru dan jingga
Salinan jingga adalah batang biru yang dibalik.
misi: satu | Pasang salinannya sampai menjadi persegi panjang
misi: enampuluh | Buat batang biru berjumlah tepat 60, lalu pasang salinannya
:::

## Kenapa begitu | Setiap pasangan sama besar

Suku pertama berpasangan dengan suku terakhir, suku kedua dengan yang kedua dari belakang, dan seterusnya. Saat satu naik $b$, pasangannya turun $b$, jadi jumlahnya tetap. Untuk kayu tadi ada 6 pasangan, masing-masing 11. Isinya $\frac{6 \times 11}{2} = 33$ batang.

## Rumus dan syaratnya | Jumlah n suku pertama

:::rumus Deret aritmetika
$$S_n = \frac n2 (a + U_n)$$
$$S_n = \frac n2 \left(2a + (n - 1)b\right)$$

Pakai yang pertama kalau suku terakhirnya diketahui.
:::

**Deret** adalah barisan yang sukunya dijumlahkan. Jumlah sebagian di tengah didapat dengan mengurangkan: suku ke-11 sampai ke-20 adalah $S_{20} - S_{10}$.

## Contoh bertahap | Cari n dulu

:::bertahap
### Kelipatan
Hitung jumlah semua kelipatan 7 di antara 1 dan 150.
1. Yang pertama 7, dan yang terakhir 147.
2. Banyaknya $n = \frac{147}{7} = 21$.
3. $S_{21} = \frac{21}{2}(7 + 147) = 21 \times 77 = 1.617$.
### Kursi stadion
Baris pertama 30 kursi, dan setiap baris berikutnya bertambah 4. Ada 16 baris.
1. Baris terakhir berisi $30 + 15 \times 4 =$ [[90]] kursi.
2. Seluruhnya $\frac{16}{2}(30 + 90) =$ [[960]] kursi.
3. Delapan baris depan berisi $\frac82(30 + 58) =$ [[352]] kursi, jadi delapan baris belakang $960 - 352 = 608$ kursi.
### Dua harga
Pada stadion tadi, delapan baris depan berharga Rp50.000 dan sisanya Rp30.000 per kursi. Berapa juta rupiah pendapatannya kalau penuh?
jawab: 35,84
satuan: juta rupiah
keliru: 48 | Tidak semua kursi berharga Rp50.000.
keliru: 28,8 | Tidak semua kursi berharga Rp30.000.
bahas: $352 \times 50.000 = 17.600.000$ dan $608 \times 30.000 = 18.240.000$. Jumlahnya 35.840.000, yaitu 35,84 juta.
:::

## Jebakan umum | Suku atau jumlah?

:::jebakan
### Un dan Sn tertukar
salah: Kursi di 16 baris adalah $U_{16}$
benar: Kursi di 16 baris adalah $S_{16}$, dan kursi di baris ke-16 adalah $U_{16}$
### Mengurangi terlalu banyak
salah: Suku ke-11 sampai ke-20 adalah $S_{20} - S_{11}$
benar: Suku ke-11 sampai ke-20 adalah $S_{20} - S_{10}$
Suku ke-11 harus tetap ikut.
:::

## Cek | Uji pemahamanmu

:::cek
Jumlah 12 suku pertama dari $2 + 5 + 8 + \dots$ adalah …

- [ ] 35
- [ ] 444
- [ ] 210
- [x] 222

Petunjuk: Suku ke-12 adalah $2 + 11 \times 3 = 35$.
Pembahasan: $\frac{12}{2}(2 + 35) = 6 \times 37 = 222$.
:::

:::cek
Jumlah semua bilangan kelipatan 5 dari 5 sampai 200 adalah …

- [ ] 4.000
- [ ] 8.200
- [x] 4.100
- [ ] 20.100

Petunjuk: Ada $\frac{200}{5} = 40$ suku.
Pembahasan: $\frac{40}{2}(5 + 200) = 20 \times 205 = 4.100$.
:::

:::cek
Diketahui $S_8 = 100$ dan $S_7 = 77$. Suku ke-8 adalah …

- [x] 23
- [ ] 177
- [ ] 12,5
- [ ] 11

Petunjuk: $S_8$ hanya lebih satu suku dari $S_7$.
Pembahasan: $U_8 = S_8 - S_7 = 100 - 77 = 23$.
:::
