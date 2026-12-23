---
judul: Meregangkan ke Samping
soal: 9, 16
ringkas: Kalau x dikali 2, grafiknya bukan melebar, tetapi menyempit menjadi separuh. Dua pegas ini menunjukkan sebabnya.
pola: matematika
sampul: gambar/dua-pegas.webp
skrip: transformasi
---

## Teka-teki | Pita di dua pegas

![Dua pegas berwarna pelangi yang terpasang di satu balok; pegas depan tertekan sampai setengah panjangnya dan pitanya ikut pindah](gambar/dua-pegas.webp)

Kedua pegas ini sama. Pegas depan ditekan sampai panjangnya tinggal separuh.

:::tebak pita
Di pegas belakang, pitanya terikat 12 cm dari balok. Berapa jarak pita itu dari balok di pegas depan?
- 4 cm
- * 6 cm
- 10 cm
- 12 cm
terbukti: Semua jarak dari balok tinggal separuh. Pitanya tetap di lilitan yang sama.
meleset: Pitanya tetap di lilitan yang sama, tetapi semua jarak dari balok tinggal separuh, jadi 6 cm.
:::

## Cari polanya | Tarik dan tekan

:::alat pegas Ubah nilai b
Lengkung asalnya berakhir di $x = 4$ dan berpuncak di $x = 2$.
misi: dua | Buat lengkungnya berakhir di $x = 2$
misi: delapan | Buat lengkungnya berakhir di $x = 8$
misi: setengah | Buat puncaknya di $x = \frac12$
:::

## Kenapa begitu | Nilainya tercapai lebih cepat

:::svg gambar/tarik-datar.svg
Tinggi setiap titik tetap, tetapi jaraknya dari sumbu $y$ tinggal separuh.
:::

Pada $y = f(2x)$, nilai $f(8)$ sudah muncul di $x = 4$, karena $2 \times 4 = 8$. Semua nilai muncul dua kali lebih cepat, jadi grafiknya menyempit.

## Rumus dan syaratnya | Dikali di dalam

:::rumus Peregangan horizontal
$$y = f(bx), \quad b > 0$$

Setiap jarak dari sumbu $y$ dikali $\frac1b$, jadi faktornya $\frac1b$. Titik $(p, q)$ pindah ke $\left(\frac{p}{b}, q\right)$.
:::

Kalau $b > 1$, grafiknya termampatkan. Kalau $0 < b < 1$, grafiknya teregang. Kadang satu grafik bisa diceritakan dengan dua cara:

| Rumus | Cerita pertama | Cerita kedua |
|---|---|---|
| $9x^2 = (3x)^2$ | diregangkan vertikal, faktor 9 | dimampatkan horizontal, faktor $\frac13$ |
| $4 \cdot 2^x = 2^{x + 2}$ | diregangkan vertikal, faktor 4 | digeser 2 ke kiri |

:::cerita
### 1884 · Meja penuh spesimen
gambar: gambar/museum.webp Cangkang berpilin, bintang laut, stoples berisi ikan, dan buku di meja peneliti hewan
D'Arcy Thompson menjadi profesor biologi di Dundee, Skotlandia. Ia yakin bentuk makhluk hidup bisa dijelaskan dengan matematika.
### 1917 · Ikan di atas kisi
gambar: gambar/ikan-kisi.webp Dua ikan di atas kisi; kisi yang kedua ditarik melebar ke belakang bersama ikannya
Dalam buku *On Growth and Form*, ia menggambar seekor ikan di atas kisi koordinat. Kisinya ditarik dan dilengkungkan, dan gambarnya menjadi mirip ikan jenis lain.
### Sekarang · Paruh burung
gambar: gambar/paruh.webp Dua burung di dahan; paruh yang satu pendek dan tebal, paruh yang lain panjang dan ramping
Cara itu menjadi dasar ilmu pengukuran bentuk. Paruh burung finch Darwin terbagi menjadi tiga kelompok. Di dalam satu kelompok, bentuknya bisa disamakan cukup dengan meregangkan panjang dan tebalnya.
### Sumber
Sumber: [MacTutor, Universitas St Andrews](https://mathshistory.st-andrews.ac.uk/DSB/Thompson_DArcy.pdf), [Embryo Project, Arizona State University](https://embryo.asu.edu/pages/growth-and-form-1917-sir-darcy-thompson), dan [jurnal Development, 2017](https://journals.biologists.com/dev/article/144/23/4284/19222/The-old-and-new-faces-of-morphology-the-legacy-of). Gambarnya ilustrasi.
:::

## Contoh bertahap | Bagi jaraknya

:::bertahap
### Dua arah
Titik $(6, 5)$ terletak pada grafik $y = f(x)$. Di mana letaknya pada $y = f(3x)$ dan $y = f\left(\frac12x\right)$?
1. Pada $f(3x)$, jaraknya dibagi 3: $(2, 5)$.
2. Pada $f\left(\frac12x\right)$, jaraknya dibagi $\frac12$, sama dengan dikali 2: $(12, 5)$.
3. Periksa: $f(3 \times 2) = f(6) = 5$. Cocok.
### Satu grafik, dua cerita
Grafik $y = \sqrt{4x}$ bisa didapat dari $y = \sqrt{x}$ dengan dua cara.
1. Pemampatan horizontal dengan faktor [[1/4|0,25]].
2. Karena $\sqrt{4x} = 2\sqrt{x}$, bisa juga peregangan vertikal dengan faktor [[2]].
3. Dengan kedua cara, grafiknya melewati $(4,$ [[4]]$)$.
### Titik potong yang pindah
Grafik $y = f(x)$ memotong sumbu $x$ di $x = 15$. Di mana grafik $y = f(5x)$ memotong sumbu $x$?
jawab: 3
keliru: 75 | Dikali 5 di dalam kurung membuat jaraknya dibagi 5.
keliru: 10 | Ini bukan pergeseran. Cari $x$ supaya $5x = 15$.
bahas: $f(5x) = 0$ saat $5x = 15$, jadi $x = 3$.
:::

:::info Catatan buku
Buku siswa menulis $y = f\left(\frac{x}{b}\right)$, jadi $b$ di sana langsung menjadi faktornya. Di sini $f(3x)$ berfaktor $\frac13$. Di halaman 163 nomor 11, "secara vertikal dengan faktor $b$" seharusnya "secara horizontal".
:::

## Jebakan umum | Kebalikan dari dugaan

:::jebakan
### Angka besar dikira melebarkan
salah: Grafik $f(6x)$ enam kali lebih lebar
benar: Lebar grafik $f(6x)$ tinggal seperenamnya
### Kuadratnya tidak ikut
salah: $x^2 + x$ dimampatkan horizontal dengan faktor $\frac12$ menjadi $2x^2 + 2x$
benar: $x^2 + x$ dimampatkan horizontal dengan faktor $\frac12$ menjadi $4x^2 + 2x$
Setiap $x$ diganti $2x$, dan $(2x)^2 = 4x^2$.
:::

## Cek | Uji pemahamanmu

:::cek
Titik $(-8, 3)$ terletak pada grafik $y = f(x)$. Pada grafik $y = f(2x)$, titik itu pindah ke …

- [ ] $(-16, 3)$
- [ ] $(-8, 6)$
- [ ] $(-6, 3)$
- [x] $(-4, 3)$

Petunjuk: Supaya $2x = -8$, berapa $x$?
Pembahasan: $2 \times (-4) = -8$, jadi nilai 3 sekarang muncul di $x = -4$.
:::

:::cek
Untuk $f(x) = \sqrt{x}$, grafik $y = f(9x)$ sama dengan grafik …

- [ ] $y = 9f(x)$
- [x] $y = 3f(x)$
- [ ] $y = \frac13f(x)$
- [ ] $y = f(x) + 3$

Petunjuk: Tulis $\sqrt{9x}$ sebagai hasil kali.
Pembahasan: $\sqrt{9x} = \sqrt{9} \cdot \sqrt{x} = 3\sqrt{x}$. Pemampatan horizontal dengan faktor $\frac19$ sama dengan peregangan vertikal dengan faktor 3.
:::

:::cek
Satu lengkungan pada grafik $y = f(x)$ selebar 12 satuan. Pada grafik $y = f\left(\frac14x\right)$, lebarnya …

- [ ] 3 satuan
- [ ] 8 satuan
- [x] 48 satuan
- [ ] 16 satuan

Petunjuk: Faktornya kebalikan dari $\frac14$.
Pembahasan: Setiap jarak dikali 4, jadi lebarnya $12 \times 4 = 48$ satuan.
:::
