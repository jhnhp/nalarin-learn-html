---
judul: Dua Kali Mengambil
soal: 16
ringkas: Lampunya padam. Dari laci berisi kaus kaki hitam dan putih, kamu mengambil dua. Sewarna atau tidak?
pola: matematika
sampul: gambar/laci-kaus-kaki.webp
skrip: peluang
---
## Teka-teki | Laci di kamar yang gelap

![Seorang anak memejamkan mata sambil merogoh laci berisi kaus kaki hitam dan putih](gambar/laci-kaus-kaki.webp)

Laci berisi 4 kaus kaki hitam dan 4 putih. Kamu mengambil dua tanpa melihat.

:::tebak laci
Mana yang lebih mungkin?
- Keduanya sewarna
- * Warnanya berbeda
- Sama mungkinnya
terbukti: Misalnya yang pertama hitam. Di laci tersisa 3 hitam dan 4 putih, jadi peluang warnanya berbeda $\frac{4}{7}$, lebih dari setengah.
meleset: Misalnya yang pertama hitam. Di laci tersisa 3 hitam dan 4 putih. Jadi peluang warnanya berbeda $\frac{4}{7}$, lebih dari setengah.
:::

## Cari polanya | Semua pasangan dalam satu tabel

:::alat laci Dikembalikan atau tidak
Tanda silang berarti kaus kaki yang sama tidak bisa terambil dua kali.
misi: setengah | Tidak dikembalikan: buat peluang beda warna tepat $\frac{1}{2}$
misi: duapertiga | Tidak dikembalikan: buat peluang beda warna tepat $\frac{2}{3}$
misi: dikembalikan | Dikembalikan dulu: buat peluang beda warna tepat $\frac{1}{2}$
:::

## Kenapa begitu | Isi lacinya berkurang satu

:::svg gambar/pohon-laci.svg
latar: gambar/pohon-kaus.webp
Kalikan peluang di sepanjang cabang, lalu jumlahkan dua cabang yang warnanya berbeda: $\frac{16}{56} + \frac{16}{56} = \frac{32}{56} = \frac{4}{7}$.
:::

## Rumus dan syaratnya | Kalikan peluang kedua pengambilan

:::rumus Dua pengambilan berurutan
$$P(A \text{ lalu } B) = P(A) \times P(B \text{ setelah } A)$$
Kalau yang pertama tidak dikembalikan, isinya berkurang satu sebelum pengambilan kedua. Kalau dikembalikan, isinya tetap.
:::

## Contoh bertahap | Kunci, kelereng, dan petugas

:::bertahap
### Dua kunci yang salah
Dari 5 kunci yang mirip, 2 cocok dengan pintunya. Dua kunci dicoba bergantian. Berapa peluang keduanya tidak cocok?
1. Kunci pertama tidak cocok: $\frac{3}{5}$.
2. Tersisa 4 kunci, dan 2 di antaranya tidak cocok: $\frac{2}{4}$.
3. Keduanya tidak cocok: $\frac{3}{5} \times \frac{2}{4} = \frac{6}{20} = \frac{3}{10}$.
### Dikembalikan dulu
Kantong berisi 2 kelereng biru dan 8 hijau. Satu kelereng diambil, dikembalikan, lalu satu diambil lagi. Berapa peluang keduanya biru?
1. Pengambilan pertama biru: $\frac{2}{10} = {}$ [[0,2]].
2. Isinya kembali 10, jadi pengambilan kedua biru juga [[0,2]].
3. Keduanya biru: $0,2 \times 0,2 = {}$ [[0,04]].
### Giliranmu
Dari 3 siswa laki-laki dan 3 siswa perempuan, dua petugas diundi satu per satu. Berapa peluang keduanya perempuan? Tulis dalam desimal.
jawab: 0,2
keliru: 0,25 | Siswa yang sudah terpilih tidak diundi lagi.
bahas: Yang pertama perempuan $\frac{3}{6}$. Tersisa 2 perempuan dari 5 siswa, $\frac{2}{5}$. Hasil kalinya $\frac{3}{6} \times \frac{2}{5} = \frac{6}{30} = 0,2$.
:::

## Jebakan umum | Sisa dan urutan

:::jebakan
### Sisanya lupa dikurangi
salah: 2 dari 5 permen merah, jadi peluang dua kali merah $\frac{2}{5} \times \frac{2}{5}$
benar: 2 dari 5 permen merah, jadi peluang dua kali merah $\frac{2}{5} \times \frac{1}{4}$
Setelah satu permen merah dimakan, tinggal 1 merah dari 4 permen.
### Satu urutan terlewat
salah: Satu merah dan satu kuning hanya berarti merah lalu kuning
benar: Satu merah dan satu kuning berarti merah lalu kuning, atau kuning lalu merah
Kalau urutannya tidak ditentukan, kedua cabang itu dijumlahkan.
:::

## Cek | Uji pemahamanmu

:::cek
Dua kartu diambil satu per satu dari kartu bernomor 1 sampai 6, tanpa dikembalikan. Kalau urutannya diperhatikan, banyak hasil yang mungkin adalah …

- [x] 30
- [ ] 36
- [ ] 12
- [ ] 15

Petunjuk: Kartu kedua diambil dari 5 kartu yang tersisa.
Pembahasan: $6 \times 5 = 30$ hasil. Kalau kartu pertama dikembalikan, barulah hasilnya $6 \times 6 = 36$.
:::

:::cek
Kantong berisi 1 kelereng merah dan 4 putih. Dua kelereng diambil tanpa dikembalikan. Peluang kelereng merahnya ikut terambil adalah …

- [ ] $\frac{1}{5}$
- [ ] $\frac{1}{4}$
- [ ] $\frac{9}{20}$
- [x] $\frac{2}{5}$

Petunjuk: Kelereng merah bisa terambil lebih dulu atau belakangan.
Pembahasan: Merah lebih dulu $\frac{1}{5}$. Putih lalu merah $\frac{4}{5} \times \frac{1}{4} = \frac{1}{5}$. Jumlahnya $\frac{1}{5} + \frac{1}{5} = \frac{2}{5}$.
:::

:::cek
Dari 10 baterai, 2 sudah habis. Dua baterai diambil sekaligus. Peluang keduanya masih bagus adalah …

- [ ] $\frac{4}{5}$
- [ ] $\frac{16}{25}$
- [x] $\frac{28}{45}$
- [ ] $\frac{1}{45}$

Petunjuk: Mengambil sekaligus sama dengan mengambil satu per satu tanpa dikembalikan.
Pembahasan: Yang pertama bagus $\frac{8}{10}$, yang kedua bagus $\frac{7}{9}$. Hasil kalinya $\frac{8}{10} \times \frac{7}{9} = \frac{56}{90} = \frac{28}{45}$.
:::
