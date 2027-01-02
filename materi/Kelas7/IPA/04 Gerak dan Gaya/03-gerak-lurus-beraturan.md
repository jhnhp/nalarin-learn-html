---
judul: Gerak Lurus Beraturan dan Grafiknya
soal: 17
ringkas: Satu garis di grafik bisa menceritakan seluruh perjalanan. Atur gerakmu sampai garisnya berimpit dengan contoh.
pola: sains
sampul: gambar/jalan-taman.webp
skrip: gerak
---
## Masalah | Perjalanan yang digambar dengan satu garis

![Seseorang berjalan di jalan taman yang lurus menuju sebuah bangku](gambar/jalan-taman.webp)

Seseorang berjalan di jalan lurus. Sebuah garis mencatat jaraknya dari detik ke detik. Garis itu naik dulu, lalu mendatar.

:::tanya
Apa yang sedang dilakukan orang itu saat garisnya mendatar?
:::

## Tebak dulu | Naik, lalu mendatar

:::tebak garis-datar
Grafik jarak terhadap waktunya naik lurus, lalu mendatar. Cerita mana yang cocok?
- Ia mendaki bukit, lalu berjalan di tempat datar
- * Ia berjalan, lalu berhenti
- Ia berjalan cepat, lalu berjalan pelan
terbukti: Garis mendatar berarti jaraknya tidak bertambah walaupun waktu terus berjalan.
meleset: Grafik ini mencatat jarak, bukan bentuk jalannya. Garis mendatar berarti jaraknya tidak bertambah, jadi orangnya berhenti.
:::

## Simulasi | Tiru grafiknya dengan gerakmu

:::alat tiru-grafik Atur kelajuan setiap 4 detik
Kalau garisnya sudah berimpit, tekan Jalankan dan lihat titik jejaknya setiap detik.
misi: satu | Tiru Grafik 1, lalu jalankan
misi: dua | Tiru Grafik 2, lalu jalankan
misi: tiga | Tiru Grafik 3, lalu jalankan
:::

## Konsep dan contoh | Kecepatan tetap, garisnya lurus

:::definisi Gerak lurus beraturan (GLB)
Gerak di lintasan lurus dengan kecepatan tetap. Dalam selang waktu yang sama, jarak yang ditempuh selalu sama.
:::

:::svg gambar/grafik-glb.svg
latar: gambar/grafik-glb.webp
Mobil ini maju 4 m setiap detik. Grafik jaraknya naik lurus, grafik kelajuannya mendatar.
:::

Karena kelajuannya tetap, jaraknya tinggal dikalikan:

$$s = v \times t$$

Samakan satuannya dulu. Kalau $v$ dalam m/s, $t$ harus dalam sekon.

### Membaca grafik jarak terhadap waktu

![Empat grafik jarak terhadap waktu: mendatar berarti diam, lurus miring berarti kelajuan tetap, makin curam berarti makin cepat, makin landai berarti makin lambat](gambar/bentuk-grafik.svg "Makin curam garisnya, makin besar kelajuannya."){520}

Kelajuan dibaca dari kecuraman garis, yaitu kenaikan jarak dibagi selang waktunya. Pada gambar mobil di atas, jarak naik 20 m dalam 5 s, jadi kelajuannya $\dfrac{20}{5} = 4$ m/s.

:::awas Grafik bukan gambar jalannya
Garis yang naik bukan berarti bendanya menanjak. Artinya, jarak yang sudah ditempuh makin besar.
:::

:::contoh
Grafik $s$-$t$ sebuah sepeda berupa garis lurus dari titik nol sampai 48 m pada detik ke-8. Berapa kelajuannya? Kalau terus begitu, berapa jaraknya setelah 15 s?

1. Kelajuan: $v = \dfrac{48}{8} = 6$ m/s.
2. Jarak setelah 15 s: $s = 6 \times 15 = 90$ m.

Jawaban: 6 m/s dan 90 m.
:::

## Di dunia nyata | Kereta memakai grafik ini

:::nyata
### Jadwal kereta api
ikon: penggaris
Jadwal kereta di Indonesia bernama Gapeka, singkatan dari Grafik Perjalanan Kereta Api. Isinya [stasiun, waktu, jarak, dan posisi perjalanan setiap kereta](https://www.antaranews.com/berita/4583690/apa-itu-gapeka-2025-jadwal-baru-perjalanan-kereta-api-per-1-februari).
:::

## Cek | Perjalanan Raka

Raka berangkat ke rumah temannya. Grafik ini dipakai untuk ketiga pertanyaan di bawahnya.

![Grafik jarak terhadap waktu: naik lurus sampai 60 m pada detik ke-20, mendatar sampai detik ke-50, lalu naik lurus sampai 120 m pada detik ke-60](gambar/perjalanan-raka.svg "Perjalanan Raka."){520}

:::cek
Berapa lama Raka berhenti?

- [ ] 20 s
- [x] 30 s
- [ ] 50 s
- [ ] 60 s

Petunjuk: Cari bagian garis yang mendatar.
Pembahasan: Garisnya mendatar dari detik ke-20 sampai detik ke-50, jadi Raka berhenti selama $50 - 20 = 30$ s.
:::

:::cek
Kelajuan Raka pada 10 detik terakhir adalah …

- [ ] 2 m/s
- [ ] 3 m/s
- [x] 6 m/s
- [ ] 12 m/s

Petunjuk: Hitung kenaikan jaraknya dulu, baru bagi dengan waktunya.
Pembahasan: Jaraknya naik dari 60 m ke 120 m dalam 10 s, jadi $v = \dfrac{120 - 60}{10} = 6$ m/s. 12 m/s muncul kalau 120 langsung dibagi 10.
:::

:::cek
Kelajuan Raka pada 20 detik pertama adalah …

- [x] 3 m/s
- [ ] 6 m/s
- [ ] 20 m/s
- [ ] 60 m/s

Petunjuk: Baca jaraknya pada detik ke-20, lalu bagi dengan waktunya.
Pembahasan: Jaraknya naik dari 0 ke 60 m dalam 20 s, jadi $v = \dfrac{60}{20} = 3$ m/s. Garis bagian ini lebih landai daripada 10 detik terakhir, jadi kelajuannya memang lebih kecil.
:::
