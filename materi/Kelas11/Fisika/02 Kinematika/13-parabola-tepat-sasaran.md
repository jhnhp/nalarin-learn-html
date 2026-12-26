---
judul: Parabola Tepat Sasaran
soal: 16 | 16 | 12
ringkas: Tendangan bebas harus lewat di atas pagar betis, lalu turun sebelum mistar. Kuncinya menghitung waktu dulu, baru tempat bolanya.
pola: sains
sampul: gambar/tendangan-bebas.webp
skrip: kinematika
---

## Masalah | Tendangan bebas

![Bola melambung dari kaki penendang, melewati kepala empat pemain bertahan, menuju gawang](gambar/tendangan-bebas.webp)

Empat pemain berdiri di antara bola dan gawang. Bola yang ditendang 20 m/s dengan sudut 30° ternyata melambung di atas mistar.

:::tebak perbaiki-tendangan
Apa yang bisa diubah supaya bolanya masuk?
- Hanya sudutnya, dibuat lebih kecil
- Hanya kelajuannya, dibuat lebih pelan
- * Salah satunya sudah cukup
terbukti: Dengan 20 m/s, sudutnya bisa diturunkan. Dengan 30°, kelajuannya bisa dikurangi. Buktikan keduanya di bawah.
meleset: Dua-duanya bisa. Ada banyak pasangan kelajuan dan sudut yang menghasilkan gol. Cari di bawah.
:::

## Simulasi | Cetak golnya

:::alat tendangan Tendangan bebas 20 m
Angka di kotak adalah tinggi bola saat melewati pagar betis dan garis gawang.
misi: sudut | Cetak gol dengan 20 m/s, hanya dengan mengubah sudutnya
misi: laju | Cetak gol dengan sudut 30°, hanya dengan mengubah kelajuannya
misi: lambung | Cetak gol bersudut minimal 50°
:::

## Konsep dan contoh | Waktunya dulu, baru tempatnya

:::svg gambar/dua-cara.svg
Kiri: jaraknya diketahui. Kanan: ketinggiannya diketahui. Waktunya selalu sama untuk kedua arah.
:::

Hitung waktunya dari arah yang diketahui, lalu pakai waktu itu untuk arah yang lain.

:::rumus Letak benda setiap saat
$$x = v_0\cos\theta \times t$$
$$y = y_0 + v_0\sin\theta \times t - \tfrac12 gt^2$$
- $y_0$: ketinggian tempat melemparnya
:::

:::bertahap
### Masuk atau tidak?
Bola ditendang 20 m/s dengan sudut 37° ($\sin 37^\circ \approx 0,6$ dan $\cos 37^\circ \approx 0,8$) ke gawang sejauh 36 m. Mistarnya setinggi 2,44 m.
1. Komponennya $20 \times 0,8 = 16$ m/s mendatar dan $20 \times 0,6 = 12$ m/s ke atas.
2. Sampai di gawang setelah $t = \frac{36}{16} = 2,25$ s.
3. Tingginya $12 \times 2,25 - 5 \times 2,25^2 \approx 1,69$ m. Masuk, karena di bawah mistar.
### Loncat indah
Atlet melompat dari papan 10 m dengan kecepatan 5 m/s ke atas dan 2 m/s mendatar.
1. Di permukaan air $10 + 5t - 5t^2 = 0$, atau $t^2 - t - 2 = 0$.
2. Akar positifnya $t =$ [[2]] s.
3. Jarak mendatarnya $2 \times 2 =$ [[4]] m.
### Bola ke atas tembok
Bola dilempar dari ketinggian 1,5 m dengan kecepatan 8 m/s mendatar dan 6 m/s ke atas. Setinggi apa bola itu 8 m dari pelemparnya?
jawab: 2,5
satuan: m
keliru: 1 | Itu tinggi dari tangan pelemparnya. Tambahkan 1,5 m.
keliru: 7,5 | Pengaruh gravitasinya belum dikurangkan.
bahas: Bola itu 8 m jauhnya setelah $\frac88 = 1$ s. Tingginya $1,5 + 6 \times 1 - 5 \times 1^2 = 2,5$ m.
:::

## Di dunia nyata | Di lapangan sungguhan

:::nyata
### Pagar betis
ikon: perisai
Saat tendangan bebas, pemain lawan harus berdiri [minimal 9,15 m](https://www.thefa.com/football-rules-governance/lawsandrules/laws/football-11-11/law-13---free-kicks) dari bola. Di jarak itu, bolanya sempat naik melewati kepala mereka.
### Udara ikut menahan
ikon: turbin
Hitungan di sini mengabaikan udara. Bola sungguhan ditahan udara, jadi jatuhnya lebih dekat.
:::

## Cek | Uji pemahamanmu

:::cek
Bola ditendang ke gawang sejauh 24 m dengan kecepatan 12 m/s mendatar dan 11 m/s ke atas. Tinggi bola di garis gawang adalah …

- [ ] 22 m
- [x] 2 m
- [ ] 42 m
- [ ] 11 m

Petunjuk: Berapa detik bolanya sampai di garis gawang?
Pembahasan: Waktunya $\frac{24}{12} = 2$ s. Tingginya $11 \times 2 - 5 \times 2^2 = 2$ m.
:::

:::cek
Batu dilempar dari tebing setinggi 25 m dengan kecepatan 6 m/s mendatar dan 20 m/s ke atas. Batu itu jatuh sejauh … dari kaki tebing.

- [ ] 12 m
- [ ] 24 m
- [ ] 60 m
- [x] 30 m

Petunjuk: Cari waktu saat tingginya nol, $25 + 20t - 5t^2 = 0$.
Pembahasan: Persamaannya menjadi $t^2 - 4t - 5 = 0$, sehingga $t = 5$ s. Jaraknya $6 \times 5 = 30$ m.
:::

:::cek
Bola ditendang ke arah balkon. Bola itu setinggi lantai balkon pada $t = 0,4$ s dan $t = 1,2$ s. Bola mendarat di balkon pada …

- [ ] 0,4 s, karena lebih dulu
- [ ] 0,8 s, di tengah keduanya
- [x] 1,2 s, karena saat itu bolanya turun
- [ ] 1,6 s, jumlah keduanya

Petunjuk: Sekali bola setinggi balkon saat naik, sekali saat turun.
Pembahasan: Pada 0,4 s bolanya masih naik. Bola baru mendarat ketika turun, yaitu pada 1,2 s.
:::
