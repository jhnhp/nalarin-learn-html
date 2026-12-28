---
judul: Orbit dan Hukum Kepler
soal: | 4 | 3, 11
ringkas: Satelit terus jatuh, tetapi tidak pernah sampai ke tanah.
pola: sains
sampul: gambar/satelit.webp
skrip: melingkar
---

## Masalah | Satelit di atas Papua

![Satelit dengan dua panel surya panjang di atas lengkung Bumi](gambar/satelit.webp)

[SATRIA-1](https://inet.detik.com/telecommunication/d-7091397/satelit-indonesia-satria-1-manfaat-hingga-cara-kerjanya) menyediakan internet untuk sekolah dan puskesmas dari ketinggian 36 ribu km. Bumi terus menariknya.

:::tanya
Kenapa satelit tidak jatuh ke Bumi?
:::

## Cerita penemuannya | Dari Mars sampai satu hukum

:::cerita
### 1600 · Praha
gambar: gambar/tycho.webp Bola langit dari kuningan dan busur sudut besar di teras menara pada malam hari
Kepler bekerja pada Tycho Brahe, pengamat langit paling teliti zaman itu. Tugasnya mencari bentuk orbit Mars.
### 1609 · Praha
gambar: gambar/orbit-mars.webp Gambar orbit di atas kertas: lingkaran merah yang meleset sedikit dari elips hitam
Orbit lingkaran meleset 8 menit busur, sekitar seperempat lebar Bulan purnama. Kepler lebih percaya pada data Tycho. Ternyata orbitnya **elips**.
### 1684 · Cambridge
gambar: gambar/tamu-newton.webp Dua orang berambut putih panjang berbicara di dekat meja kayu yang diterangi lilin
Edmond Halley bertanya: kalau gravitasi melemah dengan kuadrat jarak, seperti apa orbitnya? "Elips," jawab Newton. Ia sudah pernah menghitungnya, tetapi kertasnya hilang.
### 1687 · London
gambar: gambar/principia.webp Buku tua yang terbuka, berisi tulisan dan gambar orbit elips
Newton menulis ulang hitungannya menjadi buku, *Principia*. Halley yang membiayai cetakannya.
### Sumber
[Linda Hall Library](https://www.lindahall.org/about/news/scientist-of-the-day/johannes-kepler-4/) · [Astronomia nova](https://en.wikipedia.org/wiki/Astronomia_nova) · [APS News](https://aps.org/publications/apsnews/200007/history.cfm) · [Perpustakaan Universitas Cambridge](https://exhibitions.lib.cam.ac.uk/linesofthought/?p=168)
:::

## Tebak dulu | Meriam di puncak gunung

:::tebak meriam-gunung
Newton membayangkan meriam di gunung yang sangat tinggi, tanpa udara. Pelurunya ditembakkan mendatar, makin lama makin cepat. Akhirnya peluru itu …
- tetap jatuh ke tanah, hanya makin jauh
- melesat lurus, tidak lagi ditarik Bumi
- * mengelilingi Bumi tanpa menyentuh tanah
terbukti: Peluru tetap jatuh. Tetapi permukaan Bumi melengkung menjauh secepat pelurunya jatuh.
meleset: Peluru akhirnya mengelilingi Bumi. Ia tetap jatuh, tetapi permukaan Bumi melengkung menjauh secepat itu juga.
:::

## Simulasi | Meriam Newton

:::alat meriam Satelit dari puncak gunung
Gunung setinggi 300 km ini hanya khayalan. Waktunya dipercepat.
misi: lingkar | Buat orbit yang hampir lingkaran
misi: lonjong | Buat orbit yang lonjong
misi: lepas | Buat satelitnya lepas dari Bumi
:::

## Konsep dan contoh | Tiga hukum Kepler

:::svg gambar/kepler.svg
latar: gambar/kepler.webp
**Hukum I:** orbit planet berbentuk elips, dan Matahari berada di salah satu fokusnya. **Hukum II:** dalam waktu yang sama, luas yang disapu juga sama. Jadi, planet paling cepat di titik terdekat (perihelion) dan paling lambat di titik terjauh (aphelion).
:::

:::rumus Hukum III Kepler dan kecepatan orbit
$$\frac{T^2}{r^3} = \text{tetap}$$

$$v = \sqrt{\frac{GM}{r}}$$

$T$ periode revolusi, $r$ jarak rata-rata ke pusat, dan $M$ massa benda yang dikelilingi. Rumus kedua didapat karena gravitasi menjadi gaya sentripetalnya.
:::

Periksa sendiri dengan [data planet](https://nssdc.gsfc.nasa.gov/planetary/factsheet/index.html). Satu SA adalah jarak rata-rata Bumi ke Matahari.

| Planet | $r$ (SA) | $T$ (tahun) | $T^2 \div r^3$ |
|---|---|---|---|
| Bumi | 1 | 1 | 1,00 |
| Mars | 1,524 | 1,881 | 1,00 |
| Jupiter | 5,204 | 11,86 | 1,00 |

:::bertahap
### Komet yang jauh
Jarak rata-rata sebuah komet ke Matahari 9 SA. Berapa tahun periodenya?
1. $T^2 = r^3 = 9^3 = 729$.
2. $T = \sqrt{729} = 27$ tahun.
### Komet yang sering kembali
Sebuah komet kembali setiap 8 tahun.
1. $r^3 = T^2 = 8^2 =$ [[64]].
2. Karena $4 \times 4 \times 4 = 64$, jarak rata-ratanya [[4]] SA.
### Dua satelit
Satelit A mengorbit dengan kecepatan 6 km/s. Jari-jari orbit satelit B 4 kali jari-jari orbit A. Berapa kecepatan B?
jawab: 3
satuan: km/s
keliru: 1,5 | Itu $6 \div 4$. Di rumusnya, $r$ ada di dalam akar.
keliru: 12 | Makin jauh orbitnya, satelit makin pelan.
bahas: Kecepatan sebanding dengan $\frac{1}{\sqrt{r}}$. Jari-jarinya 4 kali, jadi kecepatannya $6 \div \sqrt{4} = 3$ km/s.
:::

## Di dunia nyata | Yang mengorbit Bumi

:::nyata
### Antena parabola
ikon: antena
SATRIA-1 mengelilingi Bumi dalam 24 jam, sama dengan putaran Bumi. Dari tanah, satelit itu tampak diam.
### Astronaut melayang
ikon: planet
Di stasiun luar angkasa, gravitasi masih ada. Astronaut melayang karena jatuh bersama stasiunnya.
### Meninggalkan Bumi
ikon: lintasan
Untuk lepas dari permukaan Bumi, pesawat luar angkasa perlu kecepatan [11,2 km/s](https://www.esa.int/kids/en/learn/Technology/Mission_control/Space_velocity).
:::

## Cek | Uji pemahamanmu

:::cek
Di alat tadi, titik kuning dibuat setiap selang waktu yang sama. Pada orbit lonjong, titiknya paling rapat di tempat yang jauh dari Bumi. Artinya, di sana satelit …

- [x] paling pelan
- [ ] paling cepat
- [ ] berhenti
- [ ] tidak ditarik Bumi

Petunjuk: Dalam waktu yang sama, jarak yang ditempuh lebih pendek.
Pembahasan: Titik yang rapat berarti jarak tempuhnya pendek, jadi satelit bergerak pelan. Ini sesuai dengan hukum II Kepler.
:::

:::cek
Sebuah satelit dipindahkan ke orbit yang lebih jauh dari Bumi. Dibandingkan dengan semula, satelit itu …

- [ ] lebih cepat, dan periodenya lebih singkat
- [ ] lebih cepat, dan periodenya lebih lama
- [ ] lebih pelan, dan periodenya lebih singkat
- [x] lebih pelan, dan periodenya lebih lama

Petunjuk: Lihat letak $r$ di kedua rumusnya.
Pembahasan: $v$ mengecil kalau $r$ membesar. Lintasannya lebih panjang dan geraknya lebih pelan, jadi periodenya lebih lama.
:::

:::cek
Astronaut melayang di dalam stasiun luar angkasa karena …

- [x] ia dan stasiunnya jatuh bersama mengelilingi Bumi
- [ ] di sana tidak ada gravitasi
- [ ] di sana tidak ada udara
- [ ] gravitasi Bulan menariknya ke atas

Petunjuk: Ingat timbangan di dalam lift yang jatuh bebas.
Pembahasan: Stasiun dan isinya punya percepatan yang sama ke arah Bumi, jadi lantainya tidak menekan astronaut.
:::
