---
judul: Meregangkan ke Atas dan ke Bawah
soal: 5 | 5 | 5
ringkas: Kalau vas ditarik sampai dua kali tingginya, hiasannya ikut naik dua kali. Hanya bagian yang menempel di rak yang tidak pindah.
pola: matematika
sampul: gambar/tiga-vas.webp
skrip: transformasi
---

## Teka-teki | Vas yang ditarik ke atas

![Tiga vas dari cetakan yang sama di atas rak: pendek, sedang, dan tinggi, dengan garis hias yang ikut tertarik](gambar/tiga-vas.webp)

Ketiga vas sama lebarnya. Vas jingga adalah vas biru yang ditarik ke atas sampai tingginya dua kali.

:::tebak vas
Garis hias terbawah di vas biru setinggi 8 cm. Setinggi apa garis itu di vas jingga?
- 8 cm
- 10 cm
- * 16 cm
- 24 cm
terbukti: Semua tinggi dikali 2, jadi garis itu naik ke $2 \times 8 = 16$ cm. Dasar vas tetap di tinggi 0.
meleset: Yang dikali 2 bukan hanya tinggi vasnya, tetapi tinggi setiap bagiannya. Jadi garis itu naik ke 16 cm.
:::

## Cari polanya | Tarik dari sumbu x

:::alat regang Tarik grafiknya
Perhatikan dua titik hijau di sumbu $x$.
misi: dalam | Buat titik terendahnya di $-6$
misi: pipih | Buat semua nilainya menjadi separuh
misi: balik | Balik grafiknya, dan buat puncaknya setinggi 4
:::

## Kenapa begitu | Yang nol tetap nol

:::svg gambar/tarik-tegak.svg
Titik hijau tidak pindah, karena $2 \times 0 = 0$.
:::

Setiap nilai $y$ dikali bilangan yang sama. Titik yang jauh dari sumbu $x$ pindah banyak, dan titik yang dekat pindah sedikit. Karena itu bentuknya berubah, tidak seperti pergeseran.

## Rumus dan syaratnya | Dikali di luar

:::rumus Peregangan vertikal dengan faktor a
$$y = a \cdot f(x)$$

Kalau $a > 1$, grafiknya **teregang** menjauhi sumbu $x$. Kalau $0 < a < 1$, grafiknya **termampatkan** ke sumbu $x$. Titik $(p, q)$ pindah ke $(p, aq)$.
:::

Kalau $a$ negatif, grafiknya juga terbalik. Misalnya, $-2f(x)$ berarti diregangkan dengan faktor 2, lalu dicerminkan terhadap sumbu $x$.

## Contoh bertahap | Kalikan semua nilainya

:::bertahap
### Seluruh rumusnya dikali
Grafik $y = |x| - 3$ diregangkan vertikal dengan faktor 2. Tentukan rumusnya.
1. Seluruh rumusnya dikali 2: $y = 2(|x| - 3)$.
2. Jadi $y = 2|x| - 6$.
3. Sudutnya pindah dari $(0, -3)$ ke $(0, -6)$, sedangkan $(3, 0)$ tetap.
### Ikuti satu titik
Titik $(-3, 8)$ terletak pada grafik $y = f(x)$.
1. Pada $y = \frac14f(x)$, titik itu pindah ke $(-3,$ [[2]]$)$.
2. Pada $y = -2f(x)$, titik itu pindah ke $(-3,$ [[-16]]$)$.
3. Yang tetap adalah koordinat [[x]]-nya.
### Cari faktornya
Grafik $y = a\sqrt{x}$ melewati titik $(9, 12)$. Berapa nilai $a$?
jawab: 4
keliru: 3 | 3 adalah $\sqrt{9}$. Bagi 12 dengan bilangan itu.
keliru: 1,33 | Bagi 12 dengan $\sqrt{9}$, bukan dengan 9.
bahas: $12 = a\sqrt{9} = 3a$, jadi $a = 4$.
:::

## Jebakan umum | Dikali, bukan ditambah

:::jebakan
### Konstantanya tertinggal
salah: $x^2 - 5$ diregangkan vertikal dengan faktor 3 menjadi $3x^2 - 5$
benar: $x^2 - 5$ diregangkan vertikal dengan faktor 3 menjadi $3x^2 - 15$
Titik $(0, -5)$ harus pindah ke $(0, -15)$.
### Memampatkan dikira menggeser
salah: Grafik $\frac12f(x)$ adalah grafik $f(x)$ yang turun $\frac12$ satuan
benar: Grafik $\frac12f(x)$ membuat setiap nilai menjadi separuh
Pergeseran memindahkan semua titik sama jauh. Pemampatan tidak.
:::

## Cek | Uji pemahamanmu

:::cek
Grafik $y = \frac13f(x)$ didapat dari $y = f(x)$ dengan …

- [ ] pergeseran $\frac13$ satuan ke bawah
- [x] pemampatan vertikal dengan faktor $\frac13$
- [ ] peregangan vertikal dengan faktor 3
- [ ] pencerminan terhadap sumbu $x$

Petunjuk: Nilai 6 menjadi berapa?
Pembahasan: Setiap nilai menjadi sepertiganya, misalnya 6 menjadi 2. Grafiknya makin dekat ke sumbu $x$.
:::

:::cek
Daerah hasil $f$ adalah $-2 \le y \le 4$. Daerah hasil $y = 3f(x)$ adalah …

- [ ] $1 \le y \le 7$
- [ ] $-2 \le y \le 12$
- [ ] $-6 \le y \le 4$
- [x] $-6 \le y \le 12$

Petunjuk: Kalikan kedua batasnya.
Pembahasan: $3 \times (-2) = -6$ dan $3 \times 4 = 12$. Pilihan $1 \le y \le 7$ didapat kalau setiap nilai ditambah 3.
:::

:::cek
Titik berikut terletak pada grafik $y = f(x)$. Yang pasti juga terletak pada grafik $y = 5f(x)$ adalah …

- [x] $(7, 0)$
- [ ] $(0, 7)$
- [ ] $(5, 1)$
- [ ] $(1, 5)$

Petunjuk: Titik mana yang tidak pindah saat ditarik dari sumbu $x$?
Pembahasan: $5 \times 0 = 0$, jadi titik di sumbu $x$ tidak pindah. Titik $(0, 7)$ pindah ke $(0, 35)$.
:::
