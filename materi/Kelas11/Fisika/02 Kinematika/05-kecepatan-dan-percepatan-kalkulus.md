---
judul: Kecepatan Sesaat
soal: | 2, 7 | 8
ringkas: Rekor lari 100 m rata-ratanya 10,4 m/s, tetapi pelarinya sempat melaju lebih dari 12 m/s. Perkecil selang waktunya untuk melihat kecepatan di satu saat.
pola: sains
sampul: gambar/pelari.webp
skrip: kinematika
---

## Masalah | Secepat apa di tengah lomba?

![Tiga pelari cepat di lintasan merah, dengan tribun penuh penonton di belakangnya](gambar/pelari.webp)

Rekor dunia lari 100 m adalah 9,58 detik. Rata-ratanya 10,4 m/s.

:::tebak rekor-lari
Saat melewati garis 70 m, kelajuan pelari itu kira-kira …
- 10,4 m/s, sama dengan rata-ratanya
- 8 m/s, karena sudah lelah
- * 12,4 m/s
terbukti: Antara 60 m dan 80 m rata-ratanya 12,4 m/s. Rata-rata seluruh lomba turun karena pelarinya mulai dari diam.
meleset: Antara 60 m dan 80 m rata-ratanya 12,4 m/s. Yang paling lambat justru 20 m pertama.
:::

:::svg gambar/lari-100.svg
Kelajuan rata-rata di setiap 20 m, dihitung dari [catatan waktunya](https://trackandfieldnews.com/wp-content/uploads/2019/08/Bolt-Berlin-WRs.pdf).
:::

Makin pendek potongannya, makin dekat hasilnya ke kecepatan di satu saat.

## Simulasi | Perkecil selangnya

:::alat perbesar Grafik posisi dan kaca pembesarnya
Garis hijau melewati dua titik di kurva. Kemiringannya adalah kecepatan rata-rata di antara kedua titik itu.
misi: kecil | Di 3 s, perkecil selangnya sampai 0,01 s. Hasilnya mendekati angka berapa?
misi: tujuh | Cari saat mobil itu melaju 7 m/s
misi: diam | Pilih bola, lalu cari saat bola itu berhenti sesaat
:::

## Konsep dan contoh | Garis singgung dan turunan

Saat selangnya mendekati nol, garis potong berubah menjadi **garis singgung**. Kemiringannya, atau **gradiennya**, adalah **kecepatan sesaat**.

:::rumus Kecepatan sesaat
$$v = \lim_{\Delta t \to 0} \frac{\Delta x}{\Delta t} = \frac{dx}{dt}$$
- $\frac{dx}{dt}$: turunan fungsi posisi terhadap waktu, dalam m/s
:::

Untuk mobil di simulasi, $x = t^2$. Hasil baginya selalu berbentuk seperti ini:

$$\frac{(t + \Delta t)^2 - t^2}{\Delta t} = 2t + \Delta t$$

Kalau $\Delta t$ mendekati nol, yang tersisa hanya $2t$. Polanya sama untuk pangkat lain.

:::rumus Turunan pangkat
$$x = At^n \quad\Rightarrow\quad v = nAt^{n-1}$$
- Setiap suku diturunkan sendiri-sendiri. Turunan $Bt$ adalah $B$, dan turunan angka tetap adalah nol.
:::

:::bertahap
### Drone terbang lurus
Posisinya $x = 0,5t^2 + 3t + 2$, dengan $x$ dalam meter dan $t$ dalam sekon. Berapa kecepatannya saat $t = 4$ s?
1. Turunkan setiap suku: $v = t + 3$.
2. Masukkan waktunya: $4 + 3 = 7$ m/s.
### Dua arah sekaligus
Posisi sebuah pesawat model $\vec{r} = t^3\hat{i} + 4t^2\hat{j}$. Setiap komponen diturunkan sendiri, jadi $\vec{v} = 3t^2\hat{i} + 8t\hat{j}$.
1. Saat $t = 2$ s, komponen $\hat{i}$ bernilai [[12]] m/s dan komponen $\hat{j}$ bernilai [[16]] m/s.
2. Besar kecepatannya [[20]] m/s.
### Bola di bidang miring
Bola didorong naik dan posisinya $x = 8t - t^2$. Pada detik ke berapa bola itu berhenti sesaat?
jawab: 4
satuan: s
keliru: 8 | Saat itu bola kembali ke $x = 0$. Yang dicari adalah saat $v = 0$.
keliru: 16 | Itu posisinya, dalam meter. Yang ditanyakan waktunya.
bahas: $v = 8 - 2t$. Kecepatannya nol saat $8 - 2t = 0$, jadi $t = 4$ s.
:::

## Di dunia nyata | Sesaat atau rata-rata?

:::nyata
### Spidometer
ikon: spidometer
Jarumnya menunjukkan kelajuan saat ini juga. Karena itu, angkanya langsung turun begitu rem diinjak.
### Dua kamera di satu jalan
ikon: jam
Pengemudi bisa mengerem sebentar di depan satu kamera. Di Australia, [sepasang kamera](https://www.transport.nsw.gov.au/roadsafety/topics-tips/speeding/enforcement-cameras/average-speed-cameras) mencatat waktu lewat di dua tempat, lalu menghitung kelajuan rata-ratanya.
:::

## Cek | Uji pemahamanmu

:::cek
Garis singgung grafik posisi terhadap waktu mendatar saat $t = 5$ s. Artinya, pada saat itu benda …

- [ ] melaju paling cepat
- [ ] berada di titik acuan
- [x] berhenti sesaat
- [ ] bergerak dengan kecepatan tetap

Petunjuk: Berapa kemiringan garis yang mendatar?
Pembahasan: Kemiringan garis singgung adalah kecepatan sesaat. Garis mendatar kemiringannya nol, jadi benda berhenti sesaat. Letaknya dibaca dari tinggi grafik, bukan dari kemiringannya.
:::

:::cek
Posisi sebuah partikel $x = 2t^3 - 3t + 1$ dalam meter. Kecepatannya saat $t = 2$ s adalah …

- [ ] 11 m/s
- [ ] 24 m/s
- [ ] 5,5 m/s
- [x] 21 m/s

Petunjuk: Turunkan dulu, baru masukkan waktunya.
Pembahasan: $v = 6t^2 - 3$. Saat $t = 2$ s nilainya $6 \times 2^2 - 3 = 21$ m/s. Angka 11 adalah posisinya, bukan kecepatannya.
:::

:::cek
Sebuah mobil menempuh 40 km dalam 30 menit. Pernyataan yang pasti benar adalah …

- [x] Ada saat ketika kelajuannya tepat 80 km/jam
- [ ] Kelajuannya selalu 80 km/jam
- [ ] Kelajuannya tidak pernah lebih dari 80 km/jam
- [ ] Kelajuannya 80 km/jam saat tiba

Petunjuk: Mungkinkah rata-ratanya 80 kalau kelajuannya selalu di bawah 80?
Pembahasan: Rata-ratanya $\frac{40}{0,5} = 80$ km/jam. Mobil mulai dari diam, jadi kadang di bawah 80 dan kadang di atasnya. Saat berpindah dari bawah ke atas, kelajuannya pasti melewati tepat 80 km/jam.
:::
