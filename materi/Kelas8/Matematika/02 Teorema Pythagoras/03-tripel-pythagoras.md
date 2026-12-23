---
judul: Tripel Pythagoras
soal: 3
ringkas: Tali dengan 12 ruas yang sama bisa membuat sudut siku-siku. Tidak perlu busur atau penggaris siku.
pola: matematika
sampul: gambar/buka-tali.webp
skrip: segitiga
---
## Teka-teki | Membuat siku dengan tali

![Dua anak merentangkan tali bersimpul pada tiga pasak di lapangan](gambar/buka-tali.webp)

Tali ini punya 12 ruas yang sama panjang. Direntangkan 3, 4, dan 5 ruas, sudutnya tepat siku-siku.

:::tebak panjang
Sekarang talinya 36 ruas. Berapa ruas tiap sisinya supaya tetap siku-siku?
- 11, 12, 13, karena tiap sisi ditambah 8
- * 9, 12, 15, karena tiap sisi dikali 3
- 12, 12, 12, supaya adil
terbukti: Dikali 3 berarti segitiganya hanya diperbesar. Bentuk dan sudutnya tetap.
meleset: Ditambah sama banyak mengubah bentuknya. Kalau dikali 3 menjadi 9, 12, 15, segitiganya hanya diperbesar.
:::

## Cari polanya | Bagi 12 ruas

:::alat tali Tali 12 ruas
Atur dua sisinya. Sisa ruasnya menjadi sisi ketiga.
misi: siku | Bentuk segitiga yang punya sudut siku-siku
misi: sama | Bentuk segitiga sama sisi
:::

Dari semua pembagian 12 ruas, hanya 3, 4, 5 yang menghasilkan siku-siku.

## Kenapa begitu | Diperbesar, sudutnya tetap

:::svg gambar/kali-sama.svg
Kalau semua sisi dikali bilangan yang sama, bentuknya tidak berubah.
:::

Dikali 3, kuadrat setiap sisi menjadi 9 kali lipat. Kedua ruas persamaannya sama-sama 9 kali lipat, jadi tetap sama.

## Rumus dan syaratnya | Tiga bilangan asli

:::definisi Tripel Pythagoras
Tiga **bilangan asli** $a$, $b$, $c$ yang memenuhi $a^2 + b^2 = c^2$, dengan $c$ yang terbesar. Kalau semuanya dikali bilangan asli yang sama, hasilnya tripel juga.
:::

:::info Membuat tripel dari bilangan ganjil
Ambil bilangan ganjil mulai dari 3, misalnya 7. Kuadratnya 49. Pecah menjadi dua bilangan berurutan: $24 + 25$. Tripelnya 7, 24, 25. Cara ini gagal untuk bilangan genap karena kuadratnya genap.
:::

## Contoh bertahap | Dari melihat sampai bisa sendiri

:::bertahap
### Memeriksa tripel
Apakah 20, 21, 29 tripel Pythagoras?
1. Bilangan terbesar 29. $29^2 = 841$
2. $20^2 + 21^2 = 400 + 441 = 841$
3. Sama, dan ketiganya bilangan asli. Jadi ya, itu tripel.
### Memakai kelipatan
Sisi siku-siku sebuah segitiga 18 cm dan 24 cm. Cari sisi miringnya tanpa mengkuadratkan.
1. Faktor terbesar yang sama dari 18 dan 24: [[6]]
2. $18 = 6 \times 3$ dan $24 = 6 \times$ [[4]]
3. Polanya 3, 4, 5, jadi sisi miringnya $6 \times 5 =$ [[30]] cm.
### Giliranmu
Sisi miring sebuah segitiga siku-siku 75 cm dan salah satu sisi siku-sikunya 21 cm. Berapa sisi yang lain?
jawab: 72
satuan: cm
keliru: 54 | Itu selisih panjangnya. Pakai kuadrat atau cari pola tripelnya.
keliru: 24 | Itu masih sisi pada tripel dasarnya. Kalikan 3.
keliru: 45 | Polanya bukan 3, 4, 5. Bagi 21 dan 75 dengan 3 dulu.
bahas: $21 = 3 \times 7$ dan $75 = 3 \times 25$. Tripel dasarnya 7, 24, 25, jadi sisi lainnya $3 \times 24 = 72$ cm.
:::

## Jebakan umum | Dikali, bukan ditambah

:::jebakan
### Menambah bilangan yang sama
salah: 3, 4, 5 tripel, jadi 4, 5, 6 juga tripel
benar: 3, 4, 5 tripel, jadi 9, 12, 15 juga tripel
Menambah 1 pada tiap sisi mengubah bentuk segitiganya.
### Bilangan terbesar ikut dijumlahkan
salah: Memeriksa $41^2 + 9^2$ untuk 9, 40, 41
benar: Memeriksa $9^2 + 40^2$, lalu membandingkannya dengan $41^2$
Bilangan terbesar selalu berdiri sendiri.
:::

## Cek | Uji pemahamanmu

:::cek
Hanya satu pilihan yang memenuhi syarat tripel. Pilihan mana?

- [ ] 5, 6, 7
- [ ] 9, 10, 14
- [ ] 7, 12, 15
- [x] 11, 60, 61

Petunjuk: Kuadratkan bilangan ganjil terkecilnya, lalu pecah menjadi dua bilangan berurutan.
Pembahasan: $11^2 = 121 = 60 + 61$. Periksa: $121 + 3.600 = 3.721 = 61^2$.
:::

:::cek
Sebuah segitiga punya sisi 1,5 m, 2 m, dan 2,5 m. Pernyataan yang benar adalah …

- [x] Segitiganya siku-siku, tetapi 1,5; 2; 2,5 bukan tripel Pythagoras
- [ ] Segitiganya siku-siku dan 1,5; 2; 2,5 tripel Pythagoras
- [ ] Segitiganya tidak siku-siku karena ada bilangan desimal
- [ ] Tidak bisa diketahui tanpa busur

Petunjuk: Baca lagi syarat bilangannya.
Pembahasan: $1,5^2 + 2^2 = 6,25 = 2,5^2$, jadi segitiganya siku-siku. Tripel Pythagoras harus terdiri atas bilangan asli.
:::

:::cek
Bilangan 12, 35, 37 adalah tripel Pythagoras. Mana yang pasti tripel juga?

- [ ] 14, 37, 39
- [ ] 22, 45, 47
- [x] 24, 70, 74
- [ ] 12, 70, 74

Petunjuk: Semua bilangannya harus dikali bilangan yang sama.
Pembahasan: $24, 70, 74$ adalah dua kali $12, 35, 37$.
:::
