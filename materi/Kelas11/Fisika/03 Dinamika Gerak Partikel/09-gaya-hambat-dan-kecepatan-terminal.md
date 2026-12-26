---
judul: Kecepatan Terminal
soal: 4
ringkas: Hambatan udara membuat benda yang jatuh berhenti bertambah cepat.
pola: sains
sampul: gambar/hujan.webp
skrip: newton
---

## Masalah | Hujan yang seharusnya melukai

![Seorang anak berpayung di jalan kampung saat hujan, ditemani seekor kucing](gambar/hujan.webp)

Tanpa udara, tetes hujan dari ketinggian 2.000 m akan sampai di tanah dengan kecepatan 200 m/s, hampir secepat pesawat penumpang. Nyatanya, tetes besar hanya sekitar [10 m/s](https://gpm.nasa.gov/resources/faq/how-fast-do-raindrops-fall).

:::tanya
Apa yang membuat tetes hujan berhenti bertambah cepat?
:::

## Tebak dulu | Saat parasut dibuka

:::tebak parasut
Penerjun sedang jatuh 55 m/s, lalu parasutnya mengembang. Selama beberapa detik, penerjun …
- bergerak ke atas
- * tetap turun, tetapi melambat
- langsung berhenti di udara
terbukti: Percepatannya ke atas, tetapi kecepatannya masih ke bawah. Jadi penerjun turun makin lambat.
meleset: Penerjun tetap turun. Percepatannya memang ke atas, dan itu mengurangi kecepatan turunnya.
:::

## Simulasi | Lompat dan atur sikapmu

:::alat terjun Penerjun 80 kg
Kecepatan akhirnya menurut [catatan penerjun](https://en.wikipedia.org/wiki/Terminal_velocity): sekitar 55 m/s telungkup dan 90 m/s merapat. Parasut 6 m/s adalah angka contoh.
misi: tetap | Telungkup sampai kecepatannya tidak bertambah lagi
misi: kejar | Kejar penerjun lain: capai 80 m/s
misi: buka | Buka parasut, lalu tunggu sampai sekitar 6 m/s
:::

## Konsep dan contoh | Hambatan mengejar berat

:::svg gambar/tiga-saat.svg
latar: gambar/tiga-saat.webp
Hambatan udara membesar saat penerjun makin cepat. Setelah sama besar dengan berat, kecepatannya tetap.
:::

:::rumus Benda yang jatuh di udara
$$a = \frac{mg - f}{m}$$

$f$ gaya hambat udara (N). Saat $f = mg$, percepatannya nol. Kecepatannya saat itu disebut **kecepatan terminal**. Di air dan fluida lain juga begitu.
:::

:::bertahap
### Belum secepat itu
Penerjun 80 kg jatuh, dan hambatan udaranya baru 500 N. Berapa percepatannya?
1. Resultannya $800 - 500 = 300$ N ke bawah.
2. $a = 300 \div 80 = 3{,}75$ m/s².
### Makin cepat, makin kecil percepatannya
Penerjun 60 kg jatuh. Beratnya 600 N.
1. Saat $f = 240$ N, percepatannya $(600 - 240) \div 60 =$ [[6]] m/s².
2. Saat $f = 600$ N, percepatannya [[0]] m/s², dan kecepatannya sudah [[tetap]].
### Parasut mengembang
Parasut penerjun 70 kg baru mengembang, dan hambatannya 1.400 N. Berapa besar perlambatannya?
jawab: 10
satuan: m/s²
keliru: 20 | Kurangi dulu dengan beratnya. Resultannya bukan 1.400 N.
keliru: 700 | Itu resultannya dalam newton. Bagi dengan massanya.
bahas: Resultannya $1.400 - 700 = 700$ N ke atas, jadi $a = 700 \div 70 = 10$ m/s² ke atas. Penerjun melambat.
:::

:::info Catatan buku
Grafik di buku halaman 77 mulai dengan garis yang hampir tegak. Saat baru jatuh, kecepatan sebenarnya naik sekitar 10 m/s setiap detik, lalu garisnya makin landai.
:::

## Di dunia nyata | Hambatan yang diatur

:::nyata
### Bulu tangkis
ikon: target
Bulu di belakang kok memberi hambatan besar. Smes yang sangat kencang pun cepat melambat.
### Biji berbulu
ikon: tunas
Biji dandelion punya bulu halus, jadi jatuhnya pelan dan bisa terbawa angin jauh.
### Pelindung angin truk
ikon: spidometer
Lengkungan di atap truk membuat udara mengalir lebih mulus. Hambatannya berkurang, jadi bahan bakarnya hemat.
:::

## Cek | Uji pemahamanmu

:::cek
Bola voli dijatuhkan dari helikopter yang diam di udara. Selama bola makin cepat, percepatannya …

- [ ] makin besar
- [x] makin kecil
- [ ] tetap 10 m/s²
- [ ] langsung nol

Petunjuk: Apa yang terjadi pada hambatan udara saat bola makin cepat?
Pembahasan: Hambatannya makin besar, jadi resultannya makin kecil. Percepatannya turun dari sekitar 10 m/s² menuju nol.
:::

:::cek
Dua parasut sama besar. Satu membawa kotak 40 kg, satu lagi kotak 90 kg. Yang kecepatan terminalnya lebih besar …

- [ ] kotak 40 kg, karena lebih ringan
- [ ] sama saja, karena parasutnya sama
- [ ] sama saja, karena $g$ sama
- [x] kotak 90 kg, karena perlu hambatan yang lebih besar

Petunjuk: Berapa hambatan yang diperlukan supaya masing-masing seimbang?
Pembahasan: Kotak 90 kg baru seimbang saat hambatannya 900 N. Dengan parasut yang sama, itu tercapai pada kecepatan yang lebih besar.
:::

:::cek
Penerjun turun dengan kecepatan tetap 6 m/s di bawah parasut. Beratnya 750 N. Hambatan udaranya …

- [x] 750 N
- [ ] lebih dari 750 N, karena parasutnya besar
- [ ] kurang dari 750 N, karena penerjun masih turun
- [ ] 125 N

Petunjuk: Kecepatannya tetap. Berapa resultannya?
Pembahasan: Resultannya nol, jadi hambatannya sama dengan beratnya, 750 N.
:::
