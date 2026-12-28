---
judul: Hukum Kedua Termodinamika dan Entropi
soal: 5, 6, 14, 16 | 6, 14 | 6, 15
ringkas: Ombak bisa merobohkan istana pasir, tetapi tidak pernah membangunnya. Cari sebabnya di dalam kotak berisi molekul.
pola: sains
sampul: gambar/istana-pasir.webp
skrip: termo
---
## Masalah | Ombak dan istana pasir

![Kiri: istana pasir bermenara dan berbendera. Kanan: istana yang sama tinggal gundukan setelah kena ombak](gambar/istana-pasir.webp)

Ombak merobohkan istana pasir dalam beberapa menit. Padahal energi ombak cukup untuk memindahkan setiap butirnya.

:::tanya
Mengapa ombak tidak pernah membangun istana pasir?
:::

## Tebak dulu | Seratus molekul

:::tebak seratus-molekul
Seratus molekul ada di sisi kiri sebuah kotak. Sekatnya dibuka. Kapan semuanya kembali ke kiri dengan sendirinya?
- beberapa menit lagi
- beberapa tahun lagi
- * praktis tidak pernah
terbukti: Peluangnya $\frac{1}{2^{100}}$. Umur alam semesta pun tidak cukup untuk menunggunya.
meleset: Praktis tidak pernah. Peluangnya $\frac{1}{2^{100}}$, dan umur alam semesta pun tidak cukup untuk menunggunya.
:::

## Simulasi | Tunggu sampai kembali

:::alat acak Kotak bersekat
Buka sekatnya, lalu ubah banyak molekulnya.
misi: merata | Buka sekatnya dan tunggu sampai isinya merata
misi: pulang | Dapatkan semua molekul kembali ke kiri dengan sendirinya
misi: sabar | Pakai 40 molekul. Berapa lama kamu harus menunggu?
:::

## Konsep dan contoh | Arah yang dipilih alam

:::definisi Entropi
Entropi ($S$) mengukur ketidakteraturan: seberapa acak zat dan energi tersebar. Butir pasir bisa membentuk gundukan dengan jauh lebih banyak cara daripada membentuk istana. Karena itu gerak acak selalu berakhir di gundukan.
:::

Proses yang berjalan sendiri ke satu arah seperti ini disebut **spontan** atau **ireversibel**.

:::rumus Hukum kedua termodinamika
Perubahan entropi pada suhu tetap, dengan $T$ dalam kelvin:
$$\Delta S = \frac{Q}{T}$$
Entropi total sistem dan lingkungannya tidak pernah berkurang:
$$\Delta S_{\text{total}} \ge 0$$
Tanda $=$ hanya untuk proses ideal yang bisa dibalik, yaitu proses **reversibel**.
:::

:::alat entropi Neraca entropi
Kalor mengalir dari satu benda ke benda lain. Ubah suhu dan arahnya.
misi: mustahil | Buat aliran kalor yang tidak pernah terjadi sendiri
misi: besar | Buat entropi totalnya bertambah 20 J/K
misi: nol | Buat entropi totalnya tetap
:::

:::svg gambar/mesin-terlarang.svg
Dua mesin yang tidak mungkin ada. Keduanya akan mengurangi entropi total.
:::

:::info Dua cara mengatakannya
**Clausius:** kalor tidak mungkin mengalir dari benda dingin ke benda panas tanpa usaha dari luar.

**Kelvin–Planck:** mesin yang bekerja dalam siklus tidak mungkin mengubah seluruh kalor menjadi usaha.

Di buku halaman 197, kata "tanpa usaha dari luar" tidak ditulis. Padahal kulkas bisa melakukannya, karena diberi usaha.
:::

:::bertahap
### Keringat yang menguap
Keringat di kulit bersuhu 33 °C menguap dan menyerap kalor 24.480 J.
1. $T = 33 + 273 = 306$ K
2. $\Delta S = \frac{24.480}{306} = 80$ J/K
3. Nilainya positif, karena kalornya masuk ke keringat.
### Teh di kamar
Teh bersuhu 57 °C melepas kalor 6.600 J ke kamar bersuhu 27 °C. Suhu keduanya dianggap tetap.
1. Teh: $\Delta S = -\frac{6.600}{330} =$ [[-20|−20]] J/K
2. Kamar: $\Delta S = +\frac{6.600}{300} =$ [[22|+22]] J/K
3. Total: [[2|+2]] J/K, jadi prosesnya spontan.
### Kalor merembes ke freezer
Kalor 13.500 J merembes dari udara bersuhu 27 °C ke dalam freezer bersuhu −3 °C. Suhu keduanya dianggap tetap. Berapa perubahan entropi totalnya?
jawab: 5
satuan: J/K
keliru: 95 | Udara kehilangan kalor, jadi bagiannya negatif.
keliru: -5 | Tandanya terbalik. Benda yang menerima kalor mendapat nilai positif.
bahas: $-\frac{13.500}{300} + \frac{13.500}{270} = -45 + 50 = +5$ J/K.
:::

:::jebakan
### Air yang membeku
salah: Entropi air berkurang saat membeku, jadi hukum kedua dilanggar.
benar: Entropi udara di sekitarnya bertambah lebih banyak. Yang tidak pernah berkurang adalah totalnya.
:::

## Di dunia nyata | Energi yang tidak bisa dipakai

:::nyata
### Kapal bertenaga laut
ikon: gelombang
Laut menyimpan energi dalam yang sangat besar. Laut juga reservoir termal: suhunya hampir tidak berubah walaupun kalornya diambil. Kapal tetap tidak bisa berjalan dengan kalor laut saja, karena tidak ada tempat yang lebih dingin untuk membuang sisanya.
### Asap dan sampah
ikon: awan-matahari
Sampah di tanah masih bisa dipungut satu per satu. Asap sudah tersebar ke mana-mana, jadi jauh lebih sulit dikumpulkan. Polusi udara lebih mudah dicegah daripada dibersihkan.
:::

## Cek | Uji pemahamanmu

:::cek
Film mana yang pasti diputar mundur?

- [ ] bandul berayun dari kiri ke kanan
- [ ] Bulan mengelilingi Bumi
- [x] asap berkumpul lalu masuk ke obat nyamuk
- [ ] bola biliar memantul di tepi meja

Petunjuk: Cari kejadian yang tidak pernah terjadi dengan sendirinya.
Pembahasan: Asap menyebar secara spontan, dan arahnya hanya satu. Tiga film lain tampak wajar dari dua arah.
:::

:::cek
Kalor yang sama berpindah dari benda 500 K ke benda 250 K. Dibandingkan entropi yang hilang dari benda panas, entropi yang didapat benda dingin …

- [ ] seperempatnya
- [ ] setengahnya
- [ ] sama besar
- [x] dua kalinya

Petunjuk: Bandingkan $\frac{Q}{500}$ dan $\frac{Q}{250}$.
Pembahasan: Suhunya setengah, jadi $\frac{Q}{T}$-nya dua kali. Entropi totalnya bertambah.
:::

:::cek
Sebuah iklan menawarkan mesin yang mengubah seluruh kalor dari air laut menjadi listrik. Mesin itu melanggar …

- [ ] hukum ke-0 termodinamika
- [ ] hukum kekekalan energi
- [x] pernyataan Kelvin–Planck
- [ ] pernyataan Clausius

Petunjuk: Jumlah energinya cocok. Apa yang tidak dibuang oleh mesin ini?
Pembahasan: Energinya kekal, tetapi mesin yang bekerja dalam siklus harus membuang sebagian kalor ke tempat yang lebih dingin.
:::
