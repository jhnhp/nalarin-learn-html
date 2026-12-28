---
judul: Tikungan Jalan
soal: | 12 | 10
ringkas: Di tikungan, gesekan ban dan kemiringan jalan menjadi gaya ke pusat.
pola: sains
sampul: gambar/velodrom.webp
skrip: melingkar
---

## Masalah | Lintasan yang nyaris seperti dinding

![Tiga pembalap sepeda melaju di tikungan velodrom berlantai kayu yang sangat miring](gambar/velodrom.webp)

Tikungan [velodrom](https://en.wikipedia.org/wiki/Velodrome) sepanjang 250 m dimiringkan sampai sekitar 45°. Yang di [Jakarta](https://en.wikipedia.org/wiki/Jakarta_International_Velodrome) juga sepanjang itu.

:::tanya
Kenapa jalannya dibuat miring, padahal lantainya kering dan rata?
:::

## Tebak dulu | Truk dan motor

:::tebak truk-motor
Truk 10 ton dan motor 200 kg memakai ban dengan koefisien gesek yang sama. Di tikungan datar yang sama, kecepatan terbesar yang aman …
- lebih kecil untuk truk
- lebih kecil untuk motor
- * sama untuk keduanya
terbukti: Truk perlu gaya yang lebih besar, tetapi gesekannya juga lebih besar. Massanya tercoret.
meleset: Sama. Truk perlu gaya yang lebih besar, tetapi gesekannya juga lebih besar, jadi massanya tercoret.
:::

## Simulasi | Lewati tikungannya

:::alat tikungan Tikungan berjari-jari 50 m
Mobil 1.000 kg. Koefisien gesek jalan kering 0,8, basah 0,45, dan es 0,05. Gambar bawah dilihat dari belakang mobil.
misi: kering | Jalan kering dan datar: cari kecepatan terbesar yang selamat
misi: basah | Jalan basah dan datar: cari lagi
misi: es | Jalan es: miringkan jalannya supaya 15 m/s selamat
:::

## Konsep dan contoh | Datar dan miring

:::svg gambar/gaya-tikungan.svg
latar: gambar/gaya-tikungan.webp
Pusat tikungannya di kanan. Di jalan datar, hanya gesekan yang mengarah ke pusat. Di jalan miring, gaya normal ikut mendorong ke sana.
:::

:::rumus Kecepatan aman di tikungan
$$v_{maks} = \sqrt{\mu_s g r}$$

$$\tan\theta = \frac{v^2}{gr}$$

Rumus pertama untuk jalan **datar**. Rumus kedua untuk jalan miring $\theta$ yang dilewati **tanpa** bantuan gesekan. $r$ jari-jari kelengkungan jalannya (m).
:::

:::bertahap
### Tikungan datar
Tikungan datar berjari-jari 80 m punya $\mu_s = 0{,}5$. Berapa kecepatan terbesarnya?
1. $\mu_s g r = 0{,}5 \times 10 \times 80 = 400$.
2. $v = \sqrt{400} = 20$ m/s, atau 72 km/jam.
### Tikungan miring
Tikungan tol berjari-jari 250 m punya $\tan\theta = 0{,}25$. Berapa kecepatan yang tidak memerlukan gesekan?
1. $v^2 = 10 \times 250 \times 0{,}25 =$ [[625]].
2. $v =$ [[25]] m/s, atau $25 \times 3{,}6 =$ [[90]] km/jam.
### Menulis rambu
Tikungan datar berjari-jari 45 m punya $\mu_s = 0{,}5$ saat basah. Berapa km/jam kecepatan terbesarnya?
jawab: 54
satuan: km/jam
keliru: 15 | Itu dalam m/s. Kalikan 3,6.
keliru: 225 | Itu $v^2$. Cari akarnya dulu.
bahas: $v^2 = 0{,}5 \times 10 \times 45 = 225$, jadi $v = 15$ m/s. Dalam km/jam, $15 \times 3{,}6 = 54$.
:::

:::info Catatan buku
Halaman 78 menulis mobil yang terlalu lambat tergelincir ke pusat. Itu hanya terjadi di jalan yang **miring dan licin**. Contoh di halaman 79 perlu $\mu_s = 2$, jauh di atas ban biasa.
:::

## Di dunia nyata | Dimiringkan supaya aman

:::nyata
### Rambu di tikungan
ikon: papan-cek
Angkanya dibuat untuk jalan basah, supaya masih ada cadangan gesekan.
### Rel kereta
ikon: garis-lurus
Rel luar dipasang lebih tinggi, jadi roda tidak terlalu menekan rel ke samping.
### Pesawat berbelok
ikon: sudut
Pesawat memiringkan sayapnya. Sebagian gaya angkatnya menarik pesawat ke arah pusat belokan.
:::

## Cek | Uji pemahamanmu

:::cek
Mobil berbelok di jalan datar tanpa tergelincir. Gaya yang mengarah ke pusat tikungan adalah …

- [ ] dorongan mesin
- [ ] berat mobil
- [ ] gaya gesek kinetis
- [x] gaya gesek statis

Petunjuk: Bannya menggelinding, tidak meluncur ke samping.
Pembahasan: Permukaan ban tidak bergeser terhadap jalan, jadi gesekannya statis, dan arahnya ke pusat.
:::

:::cek
Karena oli yang tumpah, $\mu_s$ di sebuah tikungan datar tinggal seperempatnya. Kecepatan terbesar yang aman menjadi …

- [ ] seperempatnya
- [x] setengahnya
- [ ] tetap
- [ ] dua kalinya

Petunjuk: $\mu_s$ ada di dalam akar.
Pembahasan: $\sqrt{\frac{1}{4}} = \frac{1}{2}$, jadi kecepatannya setengah dari semula.
:::

:::cek
Tikungan berjari-jari 100 m dirancang supaya mobil 20 m/s tidak memerlukan gesekan. Nilai $\tan\theta$ jalannya …

- [ ] 0,2
- [ ] 0,25
- [x] 0,4
- [ ] 2,5

Petunjuk: Hitung $v^2$ dulu, lalu bagi dengan $gr$.
Pembahasan: $\tan\theta = 400 \div (10 \times 100) = 0{,}4$.
:::
