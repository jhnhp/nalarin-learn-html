---
judul: Kisi Difraksi
soal: 19, 20 | 6, 15 | 14, 20
ringkas: Ribuan celah rapat memisahkan cahaya menjadi garis-garis warna.
pola: sains
sampul: gambar/gerhana.webp
skrip: cahaya
---

## Masalah | Garis kuning yang asing

![Para pengamat di padang terbuka saat gerhana matahari total, dengan teleskop yang diberi kotak pengurai cahaya](gambar/gerhana.webp)

Pada gerhana 1868 di India, Janssen menguraikan cahaya dari tepi Matahari. Ada [satu garis kuning](https://www.smithsonianmag.com/history/how-scientists-discovered-helium-first-alien-element-1868-180970057/) yang tidak cocok dengan unsur mana pun yang dikenal saat itu.

:::tanya
Bagaimana cara memisahkan warna cahaya sampai setajam garis?
:::

## Tebak dulu | Dari dua celah ke ribuan celah

:::tebak ribuan-celah
Dua celah membuat pita yang lebar. Kalau celahnya ribuan dengan jarak yang sama, terangnya menjadi …
- lebih lebar dan menyatu
- hilang semuanya
- * tipis dan tajam
terbukti: Semakin banyak celahnya, semakin tajam garisnya. Pakai kisinya di alat berikut.
meleset: Terangnya menjadi tipis dan tajam. Pakai kisinya di alat berikut.
:::

## Simulasi | Arahkan detektornya

**Kisi** adalah kaca atau plastik dengan ratusan garis celah di setiap milimeter.

:::alat kisi Kisi dan busur derajat
Angka di samping titik adalah ordenya. Terang pusat di 0° berorde nol.
misi: orde2 | Arahkan detektor ke titik terang orde ke-2 laser merah
misi: lima | Ganti kisinya sampai hanya ada 5 titik terang
misi: kuning | Nyalakan lampu helium, lalu arahkan detektor ke garis kuningnya
:::

## Konsep dan contoh | Semakin banyak celah, semakin tajam

:::svg gambar/banyak-celah.svg
Letak terangnya tetap. Yang berubah ketajamannya.
:::

:::rumus Kisi difraksi
$$d = \frac{1}{N}$$
$$d \sin\theta = n\lambda$$
$N$ banyak garis tiap satuan panjang, $d$ jarak antarcelah, $n$ orde terang, dan $\theta$ sudut beloknya (**sudut deviasi**).
:::

:::tips Orde tertinggi
Cahaya yang sampai ke layar punya $\sin\theta$ **kurang dari 1**. Jadi orde tertinggi adalah bilangan bulat terbesar yang masih kurang dari $\frac{d}{\lambda}$. Terangnya ada di kiri dan kanan, ditambah satu di tengah.
:::

:::contoh Berapa titik terang?
Kisi 300 garis/mm disinari cahaya satu warna. Terang ke-1 muncul di $\sin\theta = 0,18$. Berapa panjang gelombangnya, dan ada berapa titik terang di layar?

1. Jarak antarcelahnya $d = \frac{1}{300}$ mm, atau sekitar 3.333 nm.
2. Panjang gelombangnya $\lambda = d \sin\theta$, yaitu $3.333 \times 0,18 \approx 600$ nm.
3. $\frac{d}{\lambda} = \frac{3.333}{600} \approx 5,6$, jadi orde tertingginya 5.
4. Banyak titik terangnya $2 \times 5 + 1 = 11$.

Jawaban: 600 nm dan 11 titik terang
:::

:::bertahap
### Jarak antarcelah
Sebuah kisi punya 250 garis/mm. Berapa jarak antarcelahnya?
1. $d = \frac{1}{250} = 0,004$ mm
2. Itu sama dengan 4.000 nm.
### Terang di dinding
Kisi dengan $d = 12.500$ nm disinari cahaya 500 nm. Dindingnya 3 m di belakang kisi. Sudutnya kecil, jadi $\sin\theta \approx \frac{y}{L}$.
1. Untuk terang ke-1, $\sin\theta = \frac{500}{12.500} =$ [[0,04]]
2. Jaraknya dari pusat $y = 0,04 \times 300 =$ [[12]] cm
### Menebak kisinya
Cahaya 450 nm memberi terang ke-2 di $\sin\theta = 0,36$. Berapa garis/mm kisinya?
jawab: 400
satuan: garis/mm
keliru: 800 | Terangnya orde ke-2, jadi pakai $n = 2$.
bahas: $d = \frac{2 \times 450}{0,36} = 2.500$ nm, atau 0,0025 mm. Jadi $N = \frac{1}{0,0025} = 400$ garis/mm.
:::

:::info Catatan buku
Halaman 143 menyebut $N$ konstanta kisi. Biasanya **konstanta kisi** berarti $d$, jarak antarcelah, jadi periksa satuannya di soal. Pelangi di halaman 138 terjadi karena pembiasan dan pemantulan **sebagian** di butir air, bukan pemantulan total.
:::

## Di dunia nyata | Sidik jari unsur

:::svg gambar/garis-helium.svg
Garisnya dekat dengan garis natrium, tetapi tidak sama.
:::

Setiap unsur punya garis warnanya sendiri. Unsur baru itu dinamai **helium**, dari kata Yunani untuk Matahari. Baru pada 1882 garisnya [terlihat di Bumi](https://physicstoday.aip.org/news/helium-discovered), di lava Gunung Vesuvius.

:::nyata
### Pelangi di keping CD
ikon: putaran
Jalur di keping CD [berjarak 1,6 mikrometer](https://www.stonybrook.edu/laser/_carolina/project/index.html). Setiap warna keluar di sudut yang berbeda, jadi CD bekerja sebagai kisi.
### Membaca bintang
ikon: planet
Garis cahaya bintang memberi tahu unsur di dalamnya, tanpa perlu ke sana.
:::

## Cek | Uji pemahamanmu

:::cek
Kisi 500 garis/mm. Jarak antarcelahnya …

- [ ] 500 nm
- [x] 2.000 nm
- [ ] 5.000 nm
- [ ] 200 nm

Petunjuk: $d = \frac{1}{N}$. Satu milimeter sama dengan sejuta nanometer.
Pembahasan: $\frac{1.000.000}{500} = 2.000$ nm.
:::

:::cek
Cahaya putih melewati kisi. Di orde ke-1, warna yang paling jauh dari pusat adalah …

- [x] merah
- [ ] hijau
- [ ] biru
- [ ] putih

Petunjuk: Sudutnya membesar kalau panjang gelombangnya membesar.
Pembahasan: $\sin\theta = \frac{\lambda}{d}$. Merah punya panjang gelombang terpanjang, jadi sudutnya paling besar.
:::

:::cek
Untuk sebuah kisi dan laser, $\frac{d}{\lambda} = 3,7$. Banyak titik terang di layar …

- [ ] 3
- [ ] 4
- [ ] 6
- [x] 7

Petunjuk: Cari orde tertingginya. Jangan lupa sisi kiri, sisi kanan, dan pusatnya.
Pembahasan: Orde tertingginya 3, jadi banyaknya $2 \times 3 + 1 = 7$.
:::
