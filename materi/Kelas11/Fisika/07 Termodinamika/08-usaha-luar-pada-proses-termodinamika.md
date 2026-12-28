---
judul: Usaha pada Proses Termodinamika
soal: | 10
ringkas: Uap mengangkat tutup panci tanpa bantuan tangan. Seret satu titik di grafik, dan hitung usaha gas dengan menghitung kotak.
pola: sains
sampul: gambar/tutup-panci.webp
skrip: termo
---
## Masalah | Tutup panci yang berderak

![Panci biru di atas kompor gas. Uap menyembur dan mengangkat tutupnya](gambar/tutup-panci.webp)

Saat airnya mendidih, tutup panci terangkat berkali-kali. Tidak ada tangan yang mengangkatnya. Yang bekerja hanya uap.

:::tanya
Bagaimana menghitung usaha yang dilakukan gas?
:::

## Tebak dulu | Dua jalan ke tujuan yang sama

:::tebak dua-jalur
Dua gas mengembang dari 1 L menjadi 3 L, dan tekanan akhirnya sama. Gas pertama mengembang dulu di tekanan tinggi. Gas kedua tekanannya diturunkan dulu, baru mengembang. Usaha gas mana yang lebih besar?
- sama, karena awal dan akhirnya sama
- * gas pertama
- gas kedua
terbukti: Dorongannya lebih kuat sepanjang pengembangan. Usaha bergantung pada jalurnya.
meleset: Gas pertama. Dorongannya lebih kuat sepanjang pengembangan, jadi usaha bergantung pada jalurnya.
:::

## Simulasi | Seret titik B

:::alat pv Dari A ke B
Seret titik B, lalu tekan Jalankan. Satu kotak penuh di grafik bernilai 100 J.
misi: besar | Buat usahanya 800 J
misi: nol | Ubah tekanannya tanpa ada usaha sama sekali
misi: negatif | Buat usahanya negatif
misi: jalur | Diamkan titik B, lalu coba ketiga jalurnya
:::

## Konsep dan contoh | Dari dorongan ke luas

:::svg gambar/usaha-torak.svg
Gas mendorong torak dengan gaya $F = pA$ sejauh $\Delta s$. Luas dikali jarak adalah volume yang bertambah.
:::

:::rumus Usaha gas
Tekanan tetap:
$$W = p \, \Delta V$$
Tekanan berubah: $W$ adalah **luas di bawah grafik** $p\text{–}V$ (diagram $p\text{–}V$).

- $W$ positif: gas mengembang (pemuaian, ekspansi) dan mendorong lingkungan
- $W$ negatif: gas dimampatkan (pemampatan, kompresi) oleh lingkungan
- $W = 0$: volumenya tetap
:::

:::bertahap
### Piston didorong uap
Uap bertekanan tetap $2 \times 10^5$ Pa mengembang dari 3 L sampai 7 L.
1. $\Delta V = 7 - 3 = 4$ L, sama dengan $4 \times 10^{-3}$ m³.
2. $W = 2 \times 10^5 \times 4 \times 10^{-3}$
3. $W = 800$ J
### Tekanannya naik lurus
Gas mengembang dari 1 L sampai 5 L. Tekanannya naik lurus dari $2 \times 10^5$ Pa menjadi $4 \times 10^5$ Pa.
1. $\Delta V =$ [[4]] L
2. Bentuknya trapesium. Tekanan rata-ratanya [[3]] $\times 10^5$ Pa.
3. $W =$ [[1.200|1200]] J
### Gas ditekan
Gas dimampatkan pada tekanan tetap $1,5 \times 10^5$ Pa dari 9 L menjadi 4 L. Berapa usaha gas?
jawab: -750
satuan: J
keliru: 750 | Volumenya mengecil. Bagaimana tandanya?
keliru: -750000 | Ubah liter ke meter kubik dulu.
bahas: $W = 1,5 \times 10^5 \times (4 - 9) \times 10^{-3} = -750$ J. Lingkungan yang melakukan usaha pada gas.
:::

## Di dunia nyata | Gas yang bekerja

:::nyata
### Setetes air, segenggam tenaga
ikon: tetes
Satu gram air yang mendidih menjadi sekitar 1,7 liter uap. Saat mengembang, uap itu mendorong udara luar dengan usaha sekitar 170 J, cukup untuk mengangkat 17 kg setinggi satu meter.
### Memompa ban
ikon: tekanan
Kali ini kamu yang mendorong gas. Usaha gasnya negatif, dan energi dari tanganmu masuk ke udara di dalam pompa.
:::

## Cek | Uji pemahamanmu

:::cek
Gas mengembang dari 2 L menjadi 5 L pada tekanan tetap $1 \times 10^5$ Pa. Lalu volumenya ditahan, dan tekanannya naik menjadi $4 \times 10^5$ Pa. Usaha totalnya …

- [x] 300 J
- [ ] 1.200 J
- [ ] 750 J
- [ ] 900 J

Petunjuk: Berapa usahanya saat volume ditahan?
Pembahasan: Usaha hanya terjadi saat mengembang: $1 \times 10^5 \times 3 \times 10^{-3} = 300$ J.
:::

:::cek
Dua proses berangkat dari titik A dan berakhir di titik B yang sama di grafik $p\text{–}V$. Usaha gasnya …

- [ ] pasti sama besar
- [ ] pasti nol
- [ ] hanya bergantung pada suhu akhirnya
- [x] bisa berbeda, tergantung jalurnya

Petunjuk: Bandingkan luas di bawah kedua jalurnya.
Pembahasan: Usaha adalah luas di bawah jalur. Jalur yang lebih tinggi punya luas yang lebih besar.
:::

:::cek
Botol kaca yang tertutup rapat dijemur, sehingga tekanan udara di dalamnya naik. Usaha udara itu …

- [ ] positif, karena tekanannya naik
- [x] nol, karena volumenya tetap
- [ ] negatif, karena udaranya ditekan dinding
- [ ] sama besar dengan kenaikan tekanannya

Petunjuk: Apakah ada yang bergeser?
Pembahasan: Dinding kaca tidak bergeser, jadi $\Delta V = 0$ dan $W = 0$.
:::
