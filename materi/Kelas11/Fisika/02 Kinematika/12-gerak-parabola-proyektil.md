---
judul: Gerak Parabola
soal: | 5, 12 | 5, 13
ringkas: Air dari selang, bola, dan peluru melengkung dengan aturan yang sama. Kecepatan mendatarnya tetap, kecepatan tegaknya diubah gravitasi.
pola: sains
sampul: gambar/selang.webp
skrip: kinematika
---

## Masalah | Bunga di ujung bedeng

![Seorang anak menyiram bedeng bunga di seberang jalan setapak. Air dari selangnya melengkung di udara](gambar/selang.webp)

Kencang airnya tidak bisa diubah. Yang bisa diubah hanya arah ujung selangnya.

:::tebak sudut-terjauh
Supaya airnya sampai sejauh mungkin, ujung selang diarahkan …
- hampir mendatar, supaya melaju ke depan
- * miring ke atas, kira-kira 45°
- hampir tegak, supaya lama di udara
terbukti: Air butuh dua hal: melaju ke depan dan cukup lama di udara. Sudut 45° memberi gabungan yang paling jauh.
meleset: Yang hampir mendatar cepat jatuh. Yang hampir tegak lama di udara, tetapi hanya sedikit maju. Yang terjauh ada di tengahnya, 45°.
:::

## Simulasi | Atur sudutnya, siram bunganya

:::alat selang Selang air 10 m/s
Setiap semprotan meninggalkan satu titik jingga di grafik.
misi: dua | Siram bunga di 5 m dengan dua sudut yang berbeda
misi: jauh | Coba minimal tiga sudut, dan temukan yang paling jauh
misi: puncak | Ikuti satu tetes sampai ke puncaknya, lalu lihat panahnya
:::

## Konsep dan contoh | Uraikan, lalu hitung terpisah

:::svg gambar/parabola-komponen.svg
Ke samping $v_x$ tetap. Ke atas $v_y$ mengecil, nol di puncak, lalu membesar ke bawah.
:::

Uraikan dulu $v_0$ menjadi dua komponen. Setelah itu, gerak mendatarnya GLB dan gerak tegaknya seperti [benda yang dilempar ke atas](#gerak-vertikal-dan-jatuh-bebas).

:::rumus Komponen kecepatannya
$$v_x = v_0\cos\theta$$
$$v_y = v_0\sin\theta - gt$$
- $\theta$: sudut elevasi, diukur dari arah mendatar (horizontal)
:::

:::rumus Tinggi puncak dan jaraknya
$$h = \frac{v_0^2\sin^2\theta}{2g}$$
$$R = \frac{v_0^2\sin 2\theta}{g}$$
- $h$: tinggi maksimum, $R$: jangkauan, yaitu jarak mendatar sampai mendarat (m)
- Hanya berlaku kalau tempat mendaratnya **sama tinggi** dengan tempat melemparnya
:::

:::bertahap
### Bola 20 m/s
Bola ditendang 20 m/s dengan sudut 53° ($\sin 53^\circ \approx 0,8$ dan $\cos 53^\circ \approx 0,6$).
1. Komponennya $v_x = 20 \times 0,6 = 12$ m/s dan ke atas $20 \times 0,8 = 16$ m/s.
2. Sampai di puncak setelah $\frac{16}{10} = 1,6$ s, jadi di udara selama 3,2 s.
3. Tinggi puncaknya $\frac{16^2}{20} = 12,8$ m, dan jaraknya $12 \times 3,2 = 38,4$ m.
### Bola 15 m/s
Bola ditendang 15 m/s dengan sudut 37° ($\sin 37^\circ \approx 0,6$ dan $\cos 37^\circ \approx 0,8$).
1. Ke atas $15 \times 0,6 =$ [[9]] m/s dan mendatar $15 \times 0,8 = 12$ m/s.
2. Waktu di udaranya $2 \times \frac{9}{10} =$ [[1,8]] s.
3. Jaraknya $12 \times 1,8 =$ [[21,6]] m.
### Pasangan sudut
Bola ditendang dengan sudut 20°. Sudut lain berapa yang jaraknya sama, kalau kelajuannya tetap?
jawab: 70
satuan: °
keliru: 160 | Sudut 160° mengarah ke belakang. Cari pasangan yang jumlahnya 90°.
keliru: 25 | 25° adalah selisihnya dari 45°. Lebihkan 45° dengan selisih yang sama.
bahas: Dua sudut yang berpenyiku, yaitu berjumlah 90°, memberi jarak yang sama. $90^\circ - 20^\circ = 70^\circ$.
:::

## Di dunia nyata | Kenapa tidak selalu 45°?

:::nyata
### Tolak peluru
ikon: lintasan
Atlet tolak peluru melempar dengan sudut [32–35°](https://bura.brunel.ac.uk/bitstream/2438/4840/1/Fulltext.pdf), bukan 45°. Pelurunya dilepas dari atas bahu, dan lengan mendorong lebih kuat ke depan daripada ke atas.
:::

:::info Catatan buku
Menurut buku halaman 53, lintasan bola basket berbentuk parabola karena bolanya didorong miring ke atas. Dorongan miring saja belum cukup. Tanpa gravitasi, bolanya akan terus lurus. Gravitasilah yang melengkungkannya.
:::

## Cek | Uji pemahamanmu

:::cek
Bola ditendang 14 m/s dengan sudut 60°. Kelajuannya di titik tertinggi adalah … ($\cos 60^\circ = 0,5$)

- [ ] 0
- [ ] 10 m/s
- [ ] 14 m/s
- [x] 7 m/s

Petunjuk: Di puncak hanya kecepatan tegaknya yang nol.
Pembahasan: Yang tersisa kecepatan mendatarnya, $14 \times 0,5 = 7$ m/s.
:::

:::cek
Dua bola ditendang dengan kelajuan sama, sudutnya 40° dan 50°. Pernyataan yang benar …

- [x] Jaraknya sama, tetapi bola 50° lebih tinggi
- [ ] Jaraknya sama, dan tingginya juga sama
- [ ] Bola 50° mendarat lebih jauh
- [ ] Bola 40° lebih lama di udara

Petunjuk: Jumlahkan kedua sudutnya.
Pembahasan: $40^\circ + 50^\circ = 90^\circ$, jadi jaraknya sama. Bola 50° punya kecepatan ke atas yang lebih besar, sehingga lebih tinggi dan lebih lama di udara.
:::

:::cek
Kelajuan tendangannya sama. Perbandingan tinggi maksimum bola bersudut 30° dan 45° adalah … ($\sin^2 30^\circ = \frac14$ dan $\sin^2 45^\circ = \frac12$)

- [ ] 2 : 3
- [ ] 1 : 3
- [x] 1 : 2
- [ ] 1 : 1

Petunjuk: Tinggi maksimum sebanding dengan $\sin^2\theta$.
Pembahasan: Perbandingannya $\frac14 : \frac12 = 1 : 2$.
:::
