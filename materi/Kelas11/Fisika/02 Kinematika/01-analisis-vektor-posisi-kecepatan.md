---
judul: Posisi dan Perpindahan
soal: 1, 2 | 1
ringkas: Posisi dihitung dari titik acuan. Kalau titik acuannya diganti, posisimu berubah, tetapi perpindahanmu tetap.
pola: sains
sampul: gambar/ojek.webp
skrip: kinematika
---

## Masalah | "Saya di sebelah kanan, Kak"

![Pengemudi ojek berhenti di jalan. Calon penumpangnya melambai di trotoar seberang, di samping kios merah](gambar/ojek.webp)

Ojeknya sudah dekat, tetapi pengemudinya belum melihatmu. Kamu menulis, "Saya di sebelah kanan, Kak."

:::tanya
Sebelah kanannya siapa?
:::

Kananmu bisa jadi kiri bagi pengemudi. Kalian butuh patokan yang sama, misalnya kios merah itu.

:::definisi Titik acuan
Patokan untuk menyatakan posisi, disebut juga **kerangka acuan**. Benda **bergerak** kalau posisinya berubah terhadap patokan itu. Penumpang bus diam terhadap kursinya, tetapi bergerak terhadap halte.
:::

## Tebak dulu | Patokannya diganti

:::tebak ganti-acuan
Perjalanan ojek dari A ke B dicatat dua kali. Titik acuan pertama masjid, yang kedua sekolah. Apa yang sama di kedua catatan itu?
- Posisi awalnya
- Posisi akhirnya
- * Perpindahannya
terbukti: Kedua posisinya bergeser sama besar, jadi selisihnya tidak berubah.
meleset: Kedua posisi ikut berubah. Yang tetap selisihnya, yaitu perpindahan. Lihat sendiri di peta.
:::

## Simulasi | Antar penumpang di peta

:::alat acuan Satu petak 100 m
Jalankan ojeknya, lalu ganti titik acuannya.
misi: ganti | Setelah berjalan, lihat perjalanan yang sama dari ketiga titik acuan
misi: lima | Buat perpindahannya $-300\hat{i} + 400\hat{j}$ meter
misi: pulang | Tempuh paling sedikit 800 m dengan perpindahan nol
:::

## Konsep dan contoh | Selisih dua posisi

**Vektor posisi** ditarik dari titik acuan ke benda. Arah $\hat{i}$ ke kanan atau timur, dan $\hat{j}$ ke atas atau utara, seperti di [bab Vektor](/Kelas11/Fisika/01 Vektor#komponen-vektor-dan-satuan).

:::svg gambar/vektor-posisi.svg
$\vec{r}_1 = \hat{i} + 4\hat{j}$ dan $\vec{r}_2 = 5\hat{i} + \hat{j}$, jadi $\Delta\vec{r} = 4\hat{i} - 3\hat{j}$.
:::

:::rumus Perpindahan
$$\Delta\vec{r} = \vec{r}_2 - \vec{r}_1$$
$$|\Delta\vec{r}| = \sqrt{(\Delta x)^2 + (\Delta y)^2}$$
- $\vec{r}_1$ dan $\vec{r}_2$: posisi awal dan posisi akhir (m)
- $\Delta x$ dan $\Delta y$: selisih kedua komponennya (m)
:::

:::bertahap
### Kucing di halaman
Seekor kucing berpindah dari $(2\hat{i} + 5\hat{j})$ m ke $(10\hat{i} - \hat{j})$ m. Seberapa jauh perpindahannya?
1. Kurangkan tiap komponennya: $\Delta x = 10 - 2 = 8$ dan $\Delta y = -1 - 5 = -6$.
2. $\Delta\vec{r} = 8\hat{i} - 6\hat{j}$
3. $|\Delta\vec{r}| = \sqrt{8^2 + (-6)^2} = 10$ m
### Awas tanda negatif
Robot berpindah dari $(-4\hat{i} + \hat{j})$ m ke $(\hat{i} + 13\hat{j})$ m.
1. $\Delta x = 1 - (-4) =$ [[5]]
2. $\Delta y = 13 - 1 =$ [[12]]
3. $|\Delta\vec{r}| =$ [[13]] m
### Drone pemotret
Drone berpindah dari $(-3\hat{i} + 20\hat{j})$ m ke $(4\hat{i} - 4\hat{j})$ m. Berapa besar perpindahannya?
jawab: 25
satuan: m
keliru: 31 | Kedua komponennya tegak lurus, jadi pakai Pythagoras, bukan dijumlahkan.
keliru: 17 | Kedua komponennya tegak lurus, jadi pakai Pythagoras, bukan dikurangkan.
bahas: $\Delta\vec{r} = 7\hat{i} - 24\hat{j}$, jadi besarnya $\sqrt{7^2 + 24^2} = 25$ m.
:::

**Jarak** adalah panjang seluruh lintasan. Jarak tidak punya arah dan tidak pernah berkurang.

:::svg gambar/jarak-perpindahan.svg
Pelari menempuh setengah lingkaran berjari-jari 7 m.
:::

Jaraknya $\pi r \approx \frac{22}{7} \times 7 = 22$ m, dan perpindahannya hanya 14 m.

:::info Catatan buku
Buku (halaman 30) menulis bahwa benda bergerak jika posisi awalnya berbeda dengan posisi akhirnya. Pelari yang kembali ke garis start tetap bergerak, walaupun kedua posisinya sama. Yang penting, posisinya berubah **selama** ia berlari.
:::

## Di dunia nyata | Posisi dan jarak di ponselmu

:::nyata
### Titik biru di peta
ikon: antena
Ponselmu menghitung posisinya dari jarak ke [paling sedikit empat satelit](https://courses.ems.psu.edu/natureofgeoinfo/web/node/1796). Satelit keempat dipakai untuk mengoreksi jam ponselmu.
### Ongkos ojek
ikon: spidometer
Tarifnya mengikuti jarak, bukan perpindahan. Kalau memakai perpindahan, perjalanan pulang-pergi jadi gratis.
:::

## Cek | Uji pemahamanmu

:::cek
Dua siswa mencatat gerak ojek yang sama, tetapi titik acuannya berbeda. Catatan mereka yang pasti sama adalah …

- [ ] vektor posisi awalnya
- [ ] vektor posisi akhirnya
- [ ] jumlah kedua vektor posisinya
- [x] vektor perpindahannya

Petunjuk: Apa yang terjadi pada tabel saat kamu mengganti titik acuan?
Pembahasan: Kedua posisi berubah sama besar, jadi selisihnya tetap. Selisih itulah perpindahannya.
:::

:::cek
Bola menggelinding dari $(9\hat{i} + 3\hat{j})$ m ke $(-11\hat{i} + 24\hat{j})$ m. Besar perpindahannya …

- [ ] 41 m
- [x] 29 m
- [ ] 1 m
- [ ] 27 m

Petunjuk: Kurangkan dulu tiap komponennya, baru cari besarnya.
Pembahasan: $\Delta\vec{r} = -20\hat{i} + 21\hat{j}$, jadi besarnya $\sqrt{20^2 + 21^2} = 29$ m. Hasil 41 m menjumlahkan kedua komponennya begitu saja.
:::

:::cek
Seorang anak bersepeda satu putaran penuh di taman melingkar yang kelilingnya 300 m. Jarak dan besar perpindahannya adalah …

- [ ] 0 m dan 300 m
- [ ] 300 m dan 300 m
- [x] 300 m dan 0 m
- [ ] 300 m dan 150 m

Petunjuk: Di mana ia berhenti?
Pembahasan: Panjang lintasannya 300 m. Ia berhenti di tempat semula, jadi perpindahannya 0 m.
:::
