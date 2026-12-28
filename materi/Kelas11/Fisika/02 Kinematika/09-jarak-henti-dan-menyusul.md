---
judul: Jarak Henti dan Menyusul
soal: 10 | 10, 20 | 10
ringkas: Kelajuan dua kali lipat membuat jarak pengereman empat kali lipat. GLB dan GLBB digabung untuk mengerem dan menyusul.
pola: sains
sampul: gambar/bola-jalan.webp
skrip: kinematika
---

## Masalah | Bola menggelinding ke jalan

![Mobil biru di jalan perumahan, bola di depannya, dan anak yang menunggu di trotoar dekat rambu batas kecepatan 30](gambar/bola-jalan.webp)

Mobil tidak bisa langsung berhenti. Pengemudi perlu waktu untuk bereaksi, lalu rem perlu jarak untuk bekerja.

:::tebak kali-pengereman
Kelajuan mobil naik dari 30 ke 60 km/jam. Jarak pengeremannya menjadi berapa kali?
- Dua kali
- Tiga kali
- * Empat kali
terbukti: Jarak pengereman sebanding dengan kuadrat kelajuannya.
meleset: Jawabannya empat kali. Bandingkan sendiri di simulasi.
:::

## Simulasi | Sempatkah berhenti?

:::alat jarak-henti Bola 35 m di depan mobil
Tebak dulu, lalu munculkan bolanya. Catatan percobaanmu ada di tabel.
misi: dua | Bandingkan jarak pengereman di 30 dan 60 km/jam pada jalan yang sama
misi: reaksi | Berhenti sebelum bola dari 60 km/jam di jalan kering
misi: hujan | Jalan basah, waktu reaksi 1 s. Cari kelajuan tertinggi yang masih aman
:::

## Konsep dan contoh | Dua tahap berhenti

:::svg gambar/henti-vt.svg
Selama bereaksi, kelajuannya masih tetap. Luas seluruhnya adalah jarak henti.
:::

:::rumus Jarak henti
$$s_{\text{henti}} = v_0 t_r + \frac{v_0^2}{2a}$$
- $t_r$: waktu reaksi (s), $a$: perlambatan (m/s²)
- $v_0$: kelajuan awal (m/s)
:::

:::bertahap
### Motor di depan zebra cross
Motor melaju 36 km/jam. Waktu reaksinya 1,2 s dan perlambatannya 4 m/s². Berapa jarak hentinya?
1. Kelajuannya $36 : 3,6 = 10$ m/s.
2. Jarak reaksinya $10 \times 1,2 = 12$ m.
3. Jarak pengeremannya $\frac{10^2}{2 \times 4} = 12,5$ m, jadi seluruhnya 24,5 m.
### Menyusul truk
Truk melaju tetap 14 m/s. Saat truk lewat, sebuah mobil mulai bergerak dari diam dengan percepatan 4 m/s².
1. Mobil menyusul saat $14t = 2t^2$, jadi $t =$ [[7]] s.
2. Jaraknya [[98]] m dari tempat mobil mulai bergerak.
3. Kelajuan mobil saat itu $4 \times 7 =$ [[28]] m/s.
### Saling mendekat
Dua mobil mainan berjarak 60 m dan bergerak saling mendekat. Yang satu melaju tetap 4 m/s. Yang lain mulai dari diam dengan percepatan 2 m/s². Setelah berapa detik keduanya bertemu?
jawab: 6
satuan: s
keliru: 15 | Itu waktu mobil pertama sendirian. Mobil kedua juga mendekat.
keliru: 10 | Mobil kedua makin cepat, jadi jaraknya $t^2$, bukan $2t$.
bahas: Jumlah jarak keduanya 60 m, jadi $4t + t^2 = 60$. Kalau $t = 6$ s, jumlahnya $24 + 36 = 60$ m.
:::

:::alat kejar Motor menyusul mobil
Kedua kendaraan bertemu saat kedua grafiknya berpotongan.
misi: delapan | Buat motor menyusul tepat setelah 8 detik
misi: dua | Coba dua pengaturan. Saat menyusul, berapa kali kelajuan mobil?
:::

:::info Catatan buku
Halaman 50 memakai Peraturan Pemerintah Nomor 43 Tahun 1993, yang sudah diganti [PP Nomor 79 Tahun 2013](https://indonesiabaik.id/infografis/berapa-batas-kecepatan-berkendara-di-jalan). Di Gambar 2.31, tulisan "Jarak henti" hanya menandai bagian pengeremannya. Jarak reaksinya juga termasuk.
:::

## Di dunia nyata | Menjaga jarak

:::nyata
### Hitung tiga detik
ikon: jam
Di jalan tol, [jarak aman](https://oto.detik.com/tips-and-tricks-mobil/d-7333372/pahami-rumus-3-detik-di-jalan-tol-untuk-mencegah-tabrakan-beruntun) dihitung dengan waktu. Saat mobil di depan melewati sebuah tiang, kamu baru boleh melewatinya tiga detik kemudian.
### Kaget menambah jarak
ikon: jantung
Pengemudi yang sudah waspada mengerem dalam [sekitar 0,7 detik](https://visualexpert.com/Resources/reactiontime.html). Yang kaget perlu sekitar 1,5 detik, jadi mobilnya melaju lebih jauh sebelum rem bekerja.
:::

## Cek | Uji pemahamanmu

:::cek
Pengemudi melihat HP, sehingga waktu reaksinya bertambah. Yang ikut bertambah adalah …

- [ ] jarak pengereman saja
- [ ] jarak reaksi dan jarak pengereman
- [ ] perlambatan mobilnya
- [x] jarak reaksi saja

Petunjuk: Bagian mana yang terjadi sebelum rem diinjak?
Pembahasan: Jarak reaksi adalah kelajuan dikali waktu reaksi, jadi ikut bertambah. Jarak pengereman hanya bergantung pada kelajuan dan perlambatannya. Jarak hentinya tetap menjadi lebih panjang.
:::

:::cek
Mobil dengan kelajuan 24 m/s berhenti setelah mengerem sejauh 48 m. Perlambatannya …

- [x] 6 m/s²
- [ ] 12 m/s²
- [ ] 2 m/s²
- [ ] 0,5 m/s²

Petunjuk: Waktunya tidak diketahui, jadi pakai $v^2 = v_0^2 + 2a\,\Delta x$.
Pembahasan: $\frac{24^2}{2 \times 48} = 6$ m/s².
:::

:::cek
Sebuah bus melaju tetap. Tepat saat bus lewat, sebuah motor mulai bergerak dari diam dengan percepatan tetap. Saat motor menyusul bus, kelajuan motor …

- [ ] sama dengan kelajuan bus
- [ ] setengah kelajuan bus
- [x] dua kali kelajuan bus
- [ ] empat kali kelajuan bus

Petunjuk: Jarak dan waktunya sama, jadi kecepatan rata-ratanya juga sama.
Pembahasan: Kecepatan rata-rata keduanya sama. Untuk motor, rata-ratanya setengah dari kelajuan akhirnya, karena mulai dari nol. Jadi kelajuan akhirnya dua kali kelajuan bus.
:::
