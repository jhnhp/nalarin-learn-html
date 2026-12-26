---
judul: Dilempar Mendatar
soal: 12, 13 | 13 | 17, 18
ringkas: Koin yang disentil mendatar jatuh bersamaan dengan koin yang dilepas saja. Gerak ke samping dan gerak jatuhnya tidak saling memengaruhi.
pola: sains
sampul: gambar/koin-meja.webp
skrip: kinematika
---

## Masalah | Dua koin di tepi meja

![Dua koin besar, emas dan perak, di tepi laci kayu. Seorang anak siap menyentilnya, dan sebuah piring menunggu di lantai](gambar/koin-meja.webp)

Koin emas disentil mendatar. Di saat yang sama, koin perak didorong pelan dari tepi meja.

:::tebak koin-duluan
Koin mana yang lebih dulu tiba di lantai?
- Koin perak, karena jalannya lebih pendek
- Koin emas, karena lebih kencang
- * Keduanya tiba bersama
terbukti: Keduanya jatuh dari ketinggian yang sama dengan percepatan yang sama. Sentilan ke samping tidak mengubah jatuhnya.
meleset: Keduanya tiba bersama. Jalan koin emas memang lebih panjang, tetapi jarak jatuhnya sama.
:::

## Cerita penemuannya | Bentuk lintasan peluru

:::cerita
### 1537 · Italia
gambar: gambar/meriam.webp Meriam di depan benteng. Titik-titik putih naik lurus, melengkung, lalu jatuh tegak ke tanah
Niccolò Tartaglia menggambar lintasan peluru meriam dalam tiga bagian: lurus, melengkung, lalu jatuh tegak.
### Awal 1600-an · Padova
gambar: gambar/meja-percobaan.webp Bola perunggu menggelinding di papan miring di atas meja, lalu jatuh melengkung ke kertas di lantai
Galileo Galilei menggelindingkan bola di papan miring sampai lepas dari tepi meja. Tempat jatuhnya diukur, lalu angkanya ditulis di selembar kertas yang masih tersimpan sampai sekarang.
### 1638 · Leiden
gambar: gambar/buku-1638.webp Buku tua terbuka dengan gambar separuh parabola, di samping lilin dan pena bulu
Bukunya dicetak di Belanda, karena karya Galileo dilarang terbit di Italia. Isinya: gerak mendatarnya tetap, gerak jatuhnya dipercepat, dan gabungannya berbentuk **parabola**.
### Sumber
[Gambar lintasan Tartaglia](https://www.mpiwg-berlin.mpg.de/sites/default/files/migrated/p97.pdf), [kertas percobaan Galileo](https://www.mpiwg-berlin.mpg.de/Galileo_Prototype/HTML/F116_V/F116_V.HTM), dan [buku tahun 1638](https://en.wikipedia.org/wiki/Two_New_Sciences).
:::

## Simulasi | Sentil koinnya

:::alat dua-koin Dua koin, satu meja
Jejak kedua koin ditinggalkan setiap 0,1 detik.
misi: sama | Sentil dua kali dengan kelajuan berbeda dari meja yang sama, dan bandingkan waktunya
misi: piring | Daratkan koin emas di piring dari meja 0,8 m
misi: tinggi | Daratkan juga dari meja 1,25 m
:::

## Konsep dan contoh | Dua gerak sekaligus

:::svg gambar/lempar-mendatar.svg
Ke samping, jaraknya selalu sama. Ke bawah, jaraknya bertambah seperti benda jatuh bebas.
:::

:::rumus Dilempar mendatar
$$x = v_0t$$
$$y = \tfrac12 gt^2$$
$$v = \sqrt{v_x^2 + v_y^2}$$
- $x$: jarak mendatar atau horizontal, $y$: jarak jatuhnya (m)
- $v_x = v_0$ tetap, sedangkan $v_y = gt$ bertambah
:::

Waktu $t$ sama untuk kedua gerak. Karena itu, biasanya waktu jatuhnya dihitung lebih dulu.

:::bertahap
### Koin dari meja
Koin disentil 1,5 m/s dari meja setinggi 0,8 m. Di mana koin itu mendarat?
1. Waktu jatuhnya $t = \sqrt{\frac{2 \times 0,8}{10}} = 0,4$ s.
2. Jarak mendatarnya $x = 1,5 \times 0,4 = 0,6$ m.
### Karung dari helikopter
Helikopter terbang mendatar 16 m/s di ketinggian 45 m, lalu melepas karung beras.
1. Waktu jatuhnya $\sqrt{\frac{2 \times 45}{10}} =$ [[3]] s.
2. Jarak mendatarnya $16 \times 3 =$ [[48]] m.
3. Saat tiba $v_y = 30$ m/s, jadi kelajuannya $\sqrt{16^2 + 30^2} =$ [[34]] m/s.
### Lompatan kucing
Kucing melompat mendatar dari tembok setinggi 2,45 m, dan mendarat 2,1 m dari kaki tembok. Berapa kelajuan lompatannya?
jawab: 3
satuan: m/s
keliru: 0,7 | Itu waktu jatuhnya dalam detik. Pakai waktu itu untuk mencari kelajuannya.
keliru: 7 | Itu kecepatan ke bawahnya saat mendarat. Yang ditanyakan kelajuan mendatarnya.
bahas: Waktu jatuhnya $\sqrt{\frac{2 \times 2,45}{10}} = 0,7$ s, jadi kelajuannya $\frac{2,1}{0,7} = 3$ m/s.
:::

## Di dunia nyata | Melengkung karena gravitasi

:::nyata
### Bantuan dari udara
ikon: target
Pesawat melepas paket bantuan sebelum berada di atas sasarannya. Selama jatuh, paketnya masih melaju ke depan bersama pesawat.
### Air dari talang
ikon: tetes
Air yang keluar mendatar dari talang jatuh melengkung. Makin deras hujannya, makin jauh airnya jatuh, tetapi lama jatuhnya tetap.
:::

## Cek | Uji pemahamanmu

:::cek
Koin yang disentil mendatar masih berada di udara. Tanpa hambatan udara, percepatannya …

- [ ] ke samping, searah sentilannya
- [ ] miring, mengikuti arah lintasannya
- [x] lurus ke bawah
- [ ] nol, karena sudah tidak disentil

Petunjuk: Apa yang masih menarik koin itu setelah lepas dari jari?
Pembahasan: Setelah lepas, yang bekerja hanya gravitasi. Kecepatan mendatarnya tidak berubah, jadi percepatannya hanya ke bawah.
:::

:::cek
Air keluar mendatar 4 m/s dari ujung pipa setinggi 1,8 m. Air itu jatuh sejauh … dari ujung pipa.

- [x] 2,4 m
- [ ] 7,2 m
- [ ] 1,44 m
- [ ] 6,7 m

Petunjuk: Cari dulu waktu jatuhnya dari ketinggian pipa.
Pembahasan: Waktu jatuhnya $\sqrt{\frac{2 \times 1,8}{10}} = 0,6$ s, jadi jaraknya $4 \times 0,6 = 2,4$ m.
:::

:::cek
Kelajuan sentilannya tetap, tetapi mejanya dibuat 4 kali lebih tinggi. Jarak mendarat koinnya menjadi …

- [ ] 4 kali
- [x] 2 kali
- [ ] 16 kali
- [ ] tetap sama

Petunjuk: Waktu jatuhnya sebanding dengan akar ketinggiannya.
Pembahasan: Waktu jatuhnya menjadi $\sqrt{4} = 2$ kali. Kelajuan mendatarnya tetap, jadi jaraknya juga 2 kali.
:::
