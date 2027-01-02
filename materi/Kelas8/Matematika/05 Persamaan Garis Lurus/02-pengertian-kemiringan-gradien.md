---
judul: Kemiringan (Gradien)
soal: 5, 12, 13
ringkas: Jalur kursi roda yang terlalu curam berbahaya. Seberapa curam yang masih boleh? Kemiringan memberi angkanya.
pola: matematika
sampul: gambar/buka-ram.webp
skrip: garis
---
## Teka-teki | Seberapa panjang jalurnya?

![Kursi roda di depan teras rumah yang hanya punya tangga](gambar/buka-ram.webp)

Sebuah teras tingginya 90 cm dari tanah. Pengguna kursi roda perlu jalur miring untuk naik ke sana.

:::tebak panjang
Supaya jalurnya lebih landai, apa yang harus dilakukan?
- Jalurnya dipendekkan
- * Jalurnya dipanjangkan
terbukti: Tinggi yang sama dibagi ke jarak yang lebih panjang.
meleset: Kalau dipendekkan, jalurnya makin curam. Coba di alat.
:::

## Cari polanya | Bangun jalurnya

:::alat jalur Jalur kursi roda
Geser panjang mendatarnya dan perhatikan kemiringannya.
misi: aman | Buat jalur yang tidak lebih curam dari 1 : 12
misi: pendek | Temukan jalur terpendek yang masih memenuhi batas itu
:::

Batas 1 : 12 untuk jalur di luar bangunan berasal dari [Permen PUPR 14/2017, Lampiran II](https://spi.unej.ac.id/wp-content/uploads/2021/10/Lamp2-PermenPUPR14-2017.pdf).

## Kenapa begitu | Tegak dibagi mendatar

:::svg gambar/segitiga-kemiringan.svg
Tanjakan ini naik 0,4 m untuk setiap 1 m mendatar.
:::

Kemiringan menjawab satu pertanyaan: kalau maju 1 satuan mendatar, naiknya berapa? Makin besar angkanya, makin curam garisnya.

## Rumus dan syaratnya | Tanda juga punya arti

:::rumus Kemiringan atau gradien
$$m = \frac{\text{perubahan tegak}}{\text{perubahan mendatar}}$$

Dalam persen, hasilnya dikalikan 100%.
:::

:::svg gambar/empat-jenis.svg
Garis dibaca dari kiri ke kanan.
:::

- Garis mendatar tidak naik, jadi $m = 0$.
- Garis tegak perubahan mendatarnya 0. Pembagian dengan 0 tidak ada artinya, jadi garis tegak **tidak punya kemiringan**.

## Contoh bertahap | Dari melihat sampai bisa sendiri

:::bertahap
### Atap rumah
Contoh: sebuah atap naik 1,8 m untuk jarak mendatar 4 m. Tentukan kemiringannya.
1. Perubahan tegaknya 1,8 m dan perubahan mendatarnya 4 m.
2. $m = \frac{1,8}{4} = 0,45$.
3. Artinya, setiap 1 m mendatar, atap naik 0,45 m, atau 45%.
### Garis yang turun
Dari titik A ke titik B, garis bergerak 6 satuan ke kanan dan turun 3 satuan. Lengkapi.
1. Turun ditulis negatif, jadi perubahan tegaknya [[-3]].
2. Perubahan mendatarnya [[6]].
3. $m =$ [[-0,5]]
### Giliranmu
Contoh: sebuah jalan naik dengan kemiringan 8%. Berapa meter naiknya untuk jarak mendatar 350 m?
jawab: 28
satuan: meter
keliru: 2800 | 8% berarti 8 dibagi 100, yaitu 0,08.
keliru: 43,75 | Kemiringan dikali jarak mendatar, bukan jarak dibagi kemiringan.
keliru: 280 | Periksa letak koma: 8% adalah 0,08, bukan 0,8.
bahas: $0,08 \times 350 = 28$, jadi jalannya naik 28 meter.
:::

:::info Catatan buku
Halaman 227 dan 228 memakai batas kemiringan 0,15 untuk jalur kursi roda, dan menyebut 6 m cukup untuk teras 90 cm. Batas itu jauh lebih curam dari aturan di Indonesia. Dengan batas 1 : 12, jalurnya perlu $0,9 \times 12 = 10,8$ m.
:::

## Jebakan umum | Pembagian terbalik

:::jebakan
### Mendatar dibagi tegak
salah: Naik 2 m, mendatar 5 m, jadi $m = 5 : 2$
benar: Naik 2 m, mendatar 5 m, jadi $m = 2 : 5$
Yang tegak selalu di atas.
### Nol dan tidak ada dianggap sama
salah: Garis tegak kemiringannya 0
benar: Garis tegak tidak punya kemiringan
Kemiringan 0 milik garis mendatar.
:::

## Cek | Uji pemahamanmu

:::cek
Tanjakan P naik 3 m untuk jarak mendatar 8 m. Tanjakan Q naik 2 m untuk jarak mendatar 5 m. Manakah yang lebih curam?

- [x] Q, karena $0,4 > 0,375$
- [ ] P, karena naiknya lebih tinggi
- [ ] P, karena jaraknya lebih panjang
- [ ] Sama curam

Petunjuk: Hitung kemiringan masing-masing, jangan hanya membandingkan tingginya.
Pembahasan: Kemiringan P $3 : 8 = 0,375$ dan Q $2 : 5 = 0,4$. Q sedikit lebih curam walaupun naiknya lebih rendah.
:::

:::cek
Garis yang melalui $(4, 1)$ dan $(4, 9)$ …

- [ ] kemiringannya 0
- [ ] kemiringannya 8
- [x] tidak punya kemiringan
- [ ] kemiringannya 4

Petunjuk: Berapa perubahan mendatarnya?
Pembahasan: $x$ tetap 4, jadi perubahan mendatarnya 0. Garisnya tegak dan pembagian $8 : 0$ tidak ada artinya.
:::

:::cek
Sebuah garis turun 2 satuan setiap 6 satuan ke kanan. Kemiringannya …

- [ ] $\frac13$
- [ ] $-3$
- [ ] $3$
- [x] $-\frac13$

Petunjuk: Turun berarti perubahan tegaknya negatif.
Pembahasan: $\frac{-2}{6} = -\frac13$. Hasil $-3$ muncul kalau pembagiannya terbalik.
:::
