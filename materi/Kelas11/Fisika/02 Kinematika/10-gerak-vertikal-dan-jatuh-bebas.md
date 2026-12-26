---
judul: Gerak Vertikal dan Jatuh Bebas
soal: 11, 19, 20 | 4, 11 | 4, 11
ringkas: Kunci yang dilempar lurus ke atas melambat, berhenti sesaat, lalu jatuh. Percepatannya sama di sepanjang jalan, 10 m/s² ke bawah.
pola: sains
sampul: gambar/balkon.webp
skrip: kinematika
---

## Masalah | Kunci yang tertinggal

![Anak di halaman melempar kunci lurus ke atas. Temannya mengulurkan tangan dari balkon lantai dua](gambar/balkon.webp)

Temanmu di balkon lupa membawa kunci. Kamu melemparnya lurus ke atas dari halaman.

:::tebak puncak-kunci
Saat kunci berhenti sesaat di titik tertinggi, berapa percepatannya?
- Nol, karena kuncinya berhenti
- * 10 m/s² ke bawah
- 10 m/s² ke atas
terbukti: Di sana kecepatannya nol, tetapi sedang berganti dari ke atas menjadi ke bawah. Perubahan itulah percepatannya.
meleset: Percepatannya tetap 10 m/s² ke bawah. Kalau nol, kuncinya akan diam terus di udara.
:::

## Simulasi | Lempar kuncinya

:::alat lempar-atas Kunci dan gravitasi
Panah hijau adalah kecepatan, panah merah bata percepatan.
misi: pas | Ke balkon: buat kuncinya berhenti sesaat tepat di tangan temanmu
misi: puncak | Dari atap: lempar ke atas, lalu geser waktunya ke titik tertinggi
misi: atap | Dari atap: buat kuncinya tiba di tanah tepat setelah 2 detik
:::

## Konsep dan contoh | GLBB karena gravitasi

:::svg gambar/naik-turun.svg
Bola dilempar ke atas 20 m/s. Di ketinggian yang sama, kelajuannya sama.
:::

Tanpa hambatan udara, semua benda jatuh dengan percepatan yang sama, yaitu percepatan gravitasi $g$. Nilainya kira-kira 9,8 m/s². Di bab ini dipakai 10 m/s².

:::rumus Gerak vertikal, ke atas positif
$$v = v_0 - gt$$
$$y = y_0 + v_0t - \tfrac12 gt^2$$
$$v^2 = v_0^2 - 2g(y - y_0)$$
- $y_0$ dan $v_0$: ketinggian (m) dan kecepatan (m/s) saat dilempar. Kalau dilepas saja, $v_0 = 0$.
- Di titik tertinggi $v = 0$. Saat tiba di tanah $y = 0$.
:::

:::bertahap
### Kunci sampai ke balkon
Tangan temanmu 3,2 m di atas tanganmu. Berapa kecepatan awal yang pas, dan berapa lama kuncinya naik?
1. Di balkon $v = 0$, jadi $v_0^2 = 2 \times 10 \times 3,2 = 64$ dan $v_0 = 8$ m/s.
2. Dari $0 = 8 - 10t$, waktunya $t = 0,8$ s.
### Kerikil dari jembatan
Kerikil dilempar ke atas 10 m/s dari jembatan yang tingginya 40 m di atas sungai. Kapan kerikil itu tiba di air?
1. $0 = 40 + 10t - 5t^2$, atau $t^2 - 2t - 8 = 0$.
2. Faktorkan: $(t - 4)(t + 2) = 0$, jadi $t =$ [[4]] s.
3. Kecepatannya saat tiba $10 - 10 \times 4 = -30$ m/s, jadi kelajuannya [[30]] m/s.
### Dilempar ke bawah
Dari jembatan lain, kerikil dilempar lurus ke bawah 5 m/s dan tiba di air setelah 2 s. Berapa tinggi jembatannya?
jawab: 30
satuan: m
keliru: 20 | Itu kalau kerikilnya dilepas saja. Kecepatan awalnya belum dihitung.
keliru: 10 | Kecepatan awal dan gravitasinya sama-sama ke bawah, jadi keduanya dijumlahkan.
bahas: Ke bawah dianggap positif: $5 \times 2 + \frac12 \times 10 \times 2^2 = 30$ m.
:::

## Di dunia nyata | Jatuh bebas

:::nyata
### Mengukur refleks dengan penggaris
ikon: penggaris
Minta temanmu melepas penggaris di antara jarimu, lalu jepit secepatnya. Kalau penggarisnya sempat jatuh 20 cm, refleksmu 0,2 detik.
### Palu dan bulu di Bulan
ikon: planet
Astronaut Apollo 15 menjatuhkan [palu dan bulu bersamaan](https://nssdc.gsfc.nasa.gov/planetary/lunar/apollo_15_feather_drop.html) di Bulan. Keduanya tiba bersama, karena di sana tidak ada udara yang menahan bulu.
:::

## Cek | Uji pemahamanmu

:::cek
Bola dilempar lurus ke atas, lalu ditangkap lagi di ketinggian yang sama. Tanpa hambatan udara, yang benar adalah …

- [ ] waktu naiknya lebih singkat daripada waktu turunnya
- [x] kelajuannya saat ditangkap sama dengan saat dilempar
- [ ] percepatannya berbalik arah di titik tertinggi
- [ ] percepatannya nol di titik tertinggi

Petunjuk: Lihat lagi panah-panah di gambar bola tadi.
Pembahasan: Percepatannya tetap ke bawah di sepanjang jalan. Kelajuan yang hilang saat naik kembali lagi saat turun, dan waktunya juga sama.
:::

:::cek
Baut lepas dari menara air dan jatuh sejauh 16,2 m. Kelajuannya saat tiba di tanah …

- [ ] 1,8 m/s
- [ ] 16,2 m/s
- [ ] 162 m/s
- [x] 18 m/s

Petunjuk: Waktunya tidak diketahui, jadi pakai rumus ketiga.
Pembahasan: $\sqrt{2 \times 10 \times 16,2} = \sqrt{324} = 18$ m/s. Angka 1,8 adalah waktu jatuhnya dalam detik.
:::

:::cek
Dua bola dilempar lurus ke atas. Kelajuan awal bola B dua kali kelajuan awal bola A. Tinggi maksimum B …

- [x] 4 kali tinggi maksimum A
- [ ] 2 kali tinggi maksimum A
- [ ] sama dengan tinggi maksimum A
- [ ] 8 kali tinggi maksimum A

Petunjuk: Di titik tertinggi $v = 0$, jadi tingginya sebanding dengan $v_0^2$.
Pembahasan: Tinggi maksimumnya $\frac{v_0^2}{2g}$. Kalau $v_0$ menjadi dua kali, tingginya menjadi $2^2 = 4$ kali.
:::
