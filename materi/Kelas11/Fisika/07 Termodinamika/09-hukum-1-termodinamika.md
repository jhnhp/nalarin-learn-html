---
judul: Hukum Pertama Termodinamika
soal: 4, 9 | 12 | 3, 11
ringkas: Paku bisa panas karena api, bisa juga karena palu. Atur kalor dan usaha, lalu lihat energi dalam gas naik atau turun.
pola: sains
sampul: gambar/dua-paku.webp
skrip: termo
---
## Masalah | Panas tanpa api

![Kiri: ujung paku berpijar di atas api lilin. Kanan: paku di atas balok kayu dipukul palu](gambar/dua-paku.webp)

Paku kiri dipanaskan api lilin. Paku kanan hanya dipukul berkali-kali, dan ikut menjadi panas.

:::tanya
Dari mana panas paku kanan, padahal tidak ada api?
:::

## Tebak dulu | Energi yang hilang?

:::tebak sisa-kalor
Gas di dalam silinder bertorak menerima kalor 500 J. Energi dalamnya ternyata hanya bertambah 300 J. Ke mana 200 J lainnya?
- hilang
- * dipakai gas untuk mendorong torak
- tersimpan sebagai suhu
terbukti: Energi tidak pernah hilang. Yang 200 J keluar sebagai usaha.
meleset: Dipakai mendorong torak. Energi tidak pernah hilang, dan suhu bukan tempat lain: naiknya energi dalam itulah yang terlihat sebagai suhu.
:::

## Simulasi | Atur energi yang keluar masuk

:::alat neraca Tangki energi gas
Geser kalor dan usahanya. Panah ungu menunjukkan perubahan energi dalam.
misi: mampat | Tambah energi dalamnya 300 J tanpa kalor sama sekali
misi: habis | Beri kalor 400 J, tetapi suhunya tetap
misi: dingin | Buat gas mendingin padahal sedang menerima kalor
:::

## Konsep dan contoh | Energi hanya berpindah

:::rumus Hukum pertama termodinamika
$$\Delta U = Q - W$$
Energi yang masuk sebagai kalor, dikurangi energi yang keluar sebagai usaha, sama dengan perubahan energi dalam.
:::

:::svg gambar/tanda-energi.svg
Tandanya mengikuti arah energi. Kalor yang masuk positif, usaha yang dilakukan gas positif.
:::

:::info Catatan buku
Buku halaman 190 menulis bahwa usaha bertanda negatif kalau dilakukan oleh gas. Aturan itu tidak cocok dengan rumus $\Delta U = Q - W$ di halaman yang sama. Dengan rumus ini, usaha oleh gas harus positif.
:::

:::bertahap
### Dipanaskan sambil mengembang
Gas menerima kalor 1.200 J dan melakukan usaha 450 J.
1. Kalor masuk: $Q = +1.200$ J
2. Gas mendorong: $W = +450$ J
3. $\Delta U = 1.200 - 450 = 750$ J
### Ditekan sambil didinginkan
Gas ditekan dengan usaha 700 J, dan kalor 250 J keluar darinya.
1. Kalor keluar: $Q =$ [[-250|−250]] J
2. Gas ditekan: $W =$ [[-700|−700]] J
3. $\Delta U =$ [[450|+450]] J, dari $-250 - (-700)$
### Mengembang pada tekanan tetap
Gas mengembang dari 3 L menjadi 8 L pada tekanan tetap $1 \times 10^5$ Pa. Energi dalamnya bertambah 750 J. Berapa kalor yang diterimanya?
jawab: 1250
satuan: J
keliru: 250 | Kalornya harus cukup untuk energi dalam dan untuk usaha.
keliru: 750 | Gasnya juga melakukan usaha.
keliru: 500 | Itu baru usahanya.
bahas: $W = 1 \times 10^5 \times 5 \times 10^{-3} = 500$ J, jadi $Q = \Delta U + W = 750 + 500 = 1.250$ J.
:::

:::jebakan
### Tanda usaha saat gas ditekan
salah: Gas ditekan dengan usaha 200 J, jadi energi dalamnya berkurang 200 J.
benar: Usaha oleh gas bernilai −200 J. Tanpa kalor, $\Delta U = 0 - (-200) = +200$ J.
:::

## Di dunia nyata | Kalor menjadi usaha, usaha menjadi panas

![Kiri: botol kaca dengan balon merah kempis di mulutnya. Kanan: botol yang sama di mangkuk air hangat, balonnya mengembang](gambar/balon-botol.webp "Ilustrasi: botol yang sama sebelum dan sesudah direndam air hangat")

:::nyata
### Coba di rumah: balon di mulut botol
ikon: termometer
Kalor dari air hangat masuk ke udara di dalam botol. Sebagian memanaskan udaranya, sebagian lagi menjadi usaha untuk mengembangkan balon. Pakai air hangat, jangan air mendidih.
### Mesin yang jalan sendiri
ikon: gir
Mesin yang terus bekerja tanpa diberi energi tidak mungkin ada. Setiap usaha harus diambil dari kalor atau dari energi dalam.
:::

## Cek | Uji pemahamanmu

:::cek
Gas melepas kalor 150 J sambil ditekan dengan usaha 400 J. Energi dalamnya …

- [ ] berkurang 550 J
- [ ] berkurang 250 J
- [x] bertambah 250 J
- [ ] bertambah 550 J

Petunjuk: Tentukan dulu tanda $Q$ dan $W$.
Pembahasan: $Q = -150$ J dan $W = -400$ J, jadi $\Delta U = -150 - (-400) = +250$ J.
:::

:::cek
Gas ideal menerima kalor 800 J, tetapi suhunya tidak berubah. Artinya gas itu …

- [x] melakukan usaha 800 J
- [ ] ditekan dengan usaha 800 J
- [ ] menyimpan 800 J sebagai energi dalam
- [ ] kehilangan 800 J begitu saja

Petunjuk: Suhu tetap berarti $\Delta U = 0$.
Pembahasan: $0 = 800 - W$, jadi $W = 800$ J. Semua kalornya keluar sebagai usaha.
:::

:::cek
Paku yang dipukul berkali-kali menjadi panas karena …

- [ ] palu memberi kalor kepada paku
- [ ] energi baru tercipta setiap pukulan
- [x] usaha dari palu menaikkan energi dalam paku
- [ ] kalor paku berubah menjadi usaha

Petunjuk: Palunya tidak lebih panas daripada paku.
Pembahasan: Tidak ada kalor yang masuk. Energi dalamnya naik karena ada usaha dari luar.
:::
