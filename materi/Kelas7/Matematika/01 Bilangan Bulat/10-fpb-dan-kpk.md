---
judul: FPB dan KPK
soal: 15
ringkas: FPB adalah pembagi terbesar yang dimiliki bersama. KPK adalah kelipatan pertama tempat mereka bertemu.
pola: matematika
sampul: gambar/teras.webp
skrip: faktor
---
## Teka-teki | Ubin terbesar yang pas

![Tukang mengukur lantai teras. Di sampingnya ada tiga ubin persegi: biru kecil, jingga sedang, dan hijau besar](gambar/teras.webp)

Teras 300 cm kali 180 cm akan ditutup ubin persegi yang sama besar. Tidak boleh ada ubin yang dipotong. Ubin biru 30 cm, jingga 60 cm, dan hijau 90 cm.

:::tebak ubin
Ubin mana yang paling besar tetapi tetap pas?
- Biru, 30 cm
- * Jingga, 60 cm
- Hijau, 90 cm
terbukti: 60 membagi habis 300 dan juga 180. Ubin 90 cm tidak pas di sisi 300 cm.
meleset: Sisi ubin harus membagi habis 300 dan juga 180. Periksa ketiganya di alat berikut.
:::

## Cari polanya | Coba semua ukurannya

:::alat ubin Menutup teras
Geser ukuran ubinnya. Perhatikan sisi mana yang masih bersisa.
misi: tiga | Temukan tiga ukuran ubin yang pas
misi: besar | Temukan ubin terbesar yang pas
:::

## Kenapa begitu | Yang sama dan yang semua

:::alat irisan Faktor primanya dikumpulkan
Ketuk faktor yang ada di kedua sisi supaya pindah ke tengah.
misi: satu | Temukan FPB dari 20 dan 30
misi: kosong | Temukan pasangan yang bagian tengahnya kosong
misi: semua | Selesaikan ketiga pasangan
:::

Bagian tengah membagi habis keduanya, jadi hasil kalinya FPB. Semua bola yang tersisa cukup untuk membentuk kedua bilangan, jadi hasil kalinya KPK.

:::svg gambar/balok.svg
latar: gambar/balok.webp
Balok 6 dan balok 9 pertama kali berakhir bersama di 18. Jadi KPK dari 6 dan 9 adalah 18.
:::

## Rumus dan syaratnya | Pangkat terkecil, pangkat terbesar

:::rumus FPB dan KPK dari faktorisasi prima
- **FPB:** ambil faktor prima yang dimiliki **semua** bilangan, dengan pangkat **terkecil**.
- **KPK:** ambil **setiap** faktor prima yang muncul, dengan pangkat **terbesar**.
- Khusus untuk **dua** bilangan $a$ dan $b$:

$$\text{FPB} \times \text{KPK} = a \times b$$
:::

## Contoh bertahap | Dari melihat sampai bisa sendiri

:::bertahap
### Dua bilangan
Cari FPB dan KPK dari 40 dan 100.
1. Uraikan: $40 = 2^3 \times 5$ dan $100 = 2^2 \times 5^2$.
2. FPB dengan pangkat terkecil: $2^2 \times 5 = 20$.
3. KPK dengan pangkat terbesar: $2^3 \times 5^2 = 200$.
4. Periksa: $20 \times 200 = 4.000$ dan $40 \times 100 = 4.000$.
### Tiga bilangan
Cari FPB dan KPK dari 12, 15, dan 20.
1. $12 = 2^2 \times 3$, $15 = 3 \times 5$, dan $20 = 2^2 \times 5$.
2. Faktor prima yang muncul 2, 3, dan [[5]].
3. KPK $= 2^2 \times 3 \times 5 =$ [[60]]
4. Tidak ada faktor prima yang dimiliki ketiganya, jadi FPB $=$ [[1]].
### Giliranmu
FPB dua bilangan 5 dan KPK-nya 60. Salah satunya 20. Berapa bilangan yang lain?
jawab: 15
keliru: 300 | Itu hasil kali keduanya. Bagi dengan bilangan yang sudah diketahui.
keliru: 12 | FPB dari 20 dan 12 adalah 4, bukan 5.
keliru: 3 | FPB-nya ikut dikalikan dulu.
bahas: $5 \times 60 = 300$, lalu $300 : 20 = 15$. Periksa: FPB 20 dan 15 memang 5, dan KPK-nya 60.
:::

## Jebakan umum | Lihat ukurannya

:::jebakan
### FPB dan KPK tertukar
salah: FPB dari 8 dan 20 adalah 40
benar: FPB-nya 4 dan KPK-nya 40
FPB tidak pernah lebih besar dari bilangannya. KPK tidak pernah lebih kecil.
### KPK dikira selalu hasil kalinya
salah: KPK dari 6 dan 9 adalah 54
benar: KPK dari 6 dan 9 adalah 18
Hasil kali hanya tepat kalau FPB-nya 1.
:::

## Cek | Uji pemahamanmu

:::cek
Diketahui $a = 2^3 \times 3$ dan $b = 2 \times 3^2 \times 5$. FPB dari $a$ dan $b$ adalah …

- [x] $2 \times 3$
- [ ] $2^3 \times 3^2 \times 5$
- [ ] $2^3 \times 3^2$
- [ ] $2 \times 3 \times 5$

Petunjuk: Cari faktor prima yang ada di keduanya, lalu ambil pangkat terkecilnya.
Pembahasan: Yang dimiliki keduanya 2 dan 3, dengan pangkat terkecil 1. Faktor 5 hanya ada di $b$.
:::

:::cek
KPK dari 10 dan 14 adalah …

- [ ] 2
- [ ] 24
- [ ] 140
- [x] 70

Petunjuk: $10 = 2 \times 5$ dan $14 = 2 \times 7$.
Pembahasan: Ambil setiap faktor prima satu kali: $2 \times 5 \times 7 = 70$.
:::

:::cek
Karton 150 cm kali 105 cm dipotong habis menjadi persegi yang sama besar. Paling panjang, sisi perseginya …

- [ ] 5 cm
- [x] 15 cm
- [ ] 30 cm
- [ ] 35 cm

Petunjuk: Sisinya harus membagi habis 150 dan 105.
Pembahasan: $150 = 2 \times 3 \times 5^2$ dan $105 = 3 \times 5 \times 7$. FPB-nya $3 \times 5 = 15$.
:::
