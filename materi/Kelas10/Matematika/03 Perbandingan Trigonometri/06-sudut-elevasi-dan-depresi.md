---
judul: Sudut Elevasi dan Depresi
soal: 5, 10, 11
ringkas: Mendongak dan menunduk sama-sama diukur dari garis mendatar. Dari situ, jarak perahu bisa dihitung tanpa turun ke laut.
pola: matematika
sampul: gambar/tebing.webp
skrip: trigonometri
---

## Teka-teki | Seberapa jauh perahu itu?

![Penjaga di puncak tebing mengamati perahu layar di laut](gambar/tebing.webp)

Penjaga ini berada 60 m di atas laut. Ia memandang lurus ke depan dulu, lalu menunduk sampai melihat perahu.

:::tebak menunduk
Kalau perahunya menjauh, sudut menunduknya …
- makin besar
- * makin kecil
- tetap
terbukti: Makin jauh, arah pandangnya makin mendekati mendatar.
meleset: Makin kecil. Benda yang sangat jauh terlihat hampir di garis mendatar.
:::

## Cari polanya | Dari tebing dan dari perahu

:::alat tebing Geser perahunya
Bandingkan sudut di puncak tebing dengan sudut di perahu.
misi: curam | Buat sudut depresinya lebih dari 70°
misi: sama | Cari jarak yang sama dengan tinggi tebing
misi: tigapuluh | Buat sudut depresinya 30°
:::

## Kenapa begitu | Dua garis mendatar yang sejajar

Garis mendatar di puncak tebing sejajar dengan permukaan laut. Garis pandangnya memotong keduanya, jadi kedua sudutnya berseberangan dalam dan sama besar.

Karena itu sudut depresi boleh dipindahkan ke bawah, ke dalam segitiganya.

## Rumus dan syaratnya | Selalu dari garis mendatar

:::definisi Dua sudut pandang
- **Sudut elevasi**: sudut dari garis mendatar **ke atas**, saat kamu mendongak.
- **Sudut depresi**: sudut dari garis mendatar **ke bawah**, saat kamu menunduk.
:::

Garis mendatarnya setinggi mata, bukan setinggi tanah. Kalau kamu berdiri, hasil hitungannya baru tinggi di atas mata, jadi tambahkan tinggi matamu.

:::svg gambar/tinggi-mata.svg
latar: gambar/tinggi-mata.webp
Tinggi pohon = tinggi di atas mata + tinggi mata.
:::

## Contoh bertahap | Gambar segitiganya dulu

:::bertahap
### Jarak dari sudut depresi
Drone berada 90 m di atas lapangan. Kameranya melihat sebuah bola dengan sudut depresi 60°. Berapa jarak mendatar bola dari titik di bawah drone?
1. Pindahkan sudutnya ke bola. Tinggi 90 m menjadi sisi depan, jaraknya sisi samping.
2. $\tan 60^\circ = \frac{90}{d}$, jadi $d = \frac{90}{\sqrt3}$.
3. Hilangkan akar di penyebut: $d = 30\sqrt3$, atau kira-kira 52 m.
### Dengan tinggi mata
Mata Rina 1,6 m dari tanah. Dari jarak 15 m, ia melihat ujung atap dengan sudut elevasi 30°. Berapa tinggi ujung atap itu?
1. Tinggi di atas mata $15 \times \tan 30^\circ = 15 \times \frac13\sqrt3 = 5\sqrt3 \approx$ [[8,66|8,7]] m.
2. Tinggi matanya [[1,6]] m.
3. Tinggi ujung atap kira-kira [[10,26|10,3]] m.
### Mencari jaraknya
Puncak menara 31,5 m dari tanah. Mata seorang pengamat setinggi 1,5 m, dan ia melihat puncaknya dengan sudut elevasi 45°. Berapa jarak pengamat ke menara?
jawab: 30
satuan: m
keliru: 31,5 | Kurangi dulu dengan tinggi matanya.
keliru: 33 | Tinggi matanya dikurangkan, bukan ditambahkan.
bahas: Tinggi di atas mata $31,5 - 1,5 = 30$ m. Karena $\tan 45^\circ = 1$, jaraknya juga 30 m.
:::

## Jebakan umum | Letak sudutnya

:::jebakan
### Sudut depresi diukur dari garis tegak
salah: Sudut depresi adalah sudut antara tebing dan garis pandang
benar: Sudut depresi adalah sudut antara garis mendatar dan garis pandang
Kalau depresinya 30°, sudut di antara tebing dan garis pandang adalah 60°.
### Lupa tinggi mata
salah: Tinggi ujung atap 8,66 m
benar: Tinggi ujung atap $8,66 + 1,6 = 10,26$ m
:::

## Cek | Uji pemahamanmu

:::cek
Dari jendela, Bayu melihat seekor kucing di halaman dengan sudut depresi 35°. Kucing itu melihat Bayu dengan sudut elevasi …

- [ ] 55°
- [x] 35°
- [ ] 145°
- [ ] 70°

Petunjuk: Kedua garis mendatarnya sejajar.
Pembahasan: Kedua sudut itu berseberangan dalam, jadi sama besar. Angka 55° adalah sudut terhadap garis tegak.
:::

:::cek
Dari atap setinggi 24 m, sebuah mobil terlihat dengan sudut depresi 45°. Jarak mobil dari kaki gedung adalah …

- [ ] 12 m
- [ ] $24\sqrt2$ m
- [x] 24 m
- [ ] $24\sqrt3$ m

Petunjuk: Berapa nilai $\tan 45^\circ$?
Pembahasan: $\tan 45^\circ = \frac{24}{d} = 1$, jadi $d = 24$ m. Jarak $24\sqrt2$ m adalah panjang garis pandangnya.
:::

:::cek
Mata Sari 1,5 m dari tanah. Dari jarak 12 m, puncak tiang terlihat dengan sudut elevasi 60°. Tinggi tiang itu adalah …

- [x] $12\sqrt3 + 1,5$ m
- [ ] $12\sqrt3$ m
- [ ] $4\sqrt3 + 1,5$ m
- [ ] $13,5\sqrt3$ m

Petunjuk: Hitung tinggi di atas mata dulu.
Pembahasan: Di atas mata $12 \times \tan 60^\circ = 12\sqrt3$ m. Tinggi mata ditambahkan sesudah itu, bukan ikut dikalikan.
:::
