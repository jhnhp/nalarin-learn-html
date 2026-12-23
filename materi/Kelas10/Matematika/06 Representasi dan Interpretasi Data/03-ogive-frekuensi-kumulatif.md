---
judul: Ogive
ringkas: Jumlahkan terus dari kelas pertama, dan kamu bisa tahu berapa orang yang nilainya di bawah angka mana pun.
pola: matematika
sampul: gambar/tangga-jumlah.webp
skrip: data
---

## Teka-teki | Tangga yang tidak pernah turun

![Lima anak tangga berwarna bertuliskan 6, 20, 37, 46, dan 50; seorang anak berdiri di puncaknya](gambar/tangga-jumlah.webp)

Tangga ini dibuat dari tabel waktu tempuh 50 siswa. Frekuensi kelasnya 6, 14, 17, 9, dan 4.

:::tanya
Kenapa anak tangga kedua bertuliskan 20, padahal frekuensinya 14?
:::

## Cari polanya | Jumlahkan yang sebelumnya

| Kurang dari | Banyak siswa |
|:--:|:--:|
| 10,5 menit | 6 |
| 20,5 menit | $6 + 14 = 20$ |
| 30,5 menit | $20 + 17 = 37$ |
| 40,5 menit | $37 + 9 = 46$ |
| 50,5 menit | $46 + 4 = 50$ |

Jumlah yang terus ditambah seperti ini disebut **frekuensi kumulatif**. Kurvanya disebut **ogive**.

:::alat ogive Baca kurvanya
Geser waktunya, lalu baca berapa siswa yang ada di bawahnya.
misi: separuh | Cari waktu yang membagi siswa menjadi 25 dan 25
misi: sepuluh | Cari waktu yang hanya dilewati sekitar 10 siswa
:::

## Kenapa begitu | Titiknya di tepi kelas

Semua siswa di kelas 11–20 baru terhitung setelah melewati 20,5. Karena itu titik ogive diletakkan di **tepi atas** kelas, bukan di titik tengahnya.

Bagian yang paling curam adalah kelas yang isinya paling banyak. Ogive "kurang dari" tidak pernah turun, karena jumlahnya hanya bisa bertambah.

## Rumus dan syaratnya | Dua arah

| Jenis | Mulai dari | Berakhir di |
|---|---|---|
| Kurang dari | 0 | Jumlah seluruh data |
| Lebih dari | Jumlah seluruh data | 0 |

:::rumus Hubungan keduanya
$$\text{lebih dari} = \text{jumlah data} - \text{kurang dari}$$
:::

## Contoh bertahap | Membaca tabel kumulatif

Dua contoh terakhir memakai berat 40 paket ini.

| Berat (kg) | 1–5 | 6–10 | 11–15 | 16–20 | 21–25 |
|:--:|:--:|:--:|:--:|:--:|:--:|
| Paket | 5 | 9 | 14 | 8 | 4 |

:::bertahap
### Dari tabel waktu tempuh
Berapa persen siswa yang waktu tempuhnya lebih dari 30,5 menit?
1. Kurang dari 30,5 menit ada 37 siswa.
2. Lebih dari itu $50 - 37 = 13$ siswa.
3. Persentasenya $\frac{13}{50} \times 100\% = 26\%$.
### Dari berat paket
Lengkapi frekuensi kumulatifnya.
1. Kurang dari 10,5 kg: [[14]] paket.
2. Kurang dari 15,5 kg: [[28]] paket.
3. Lebih dari 15,5 kg: [[12]] paket.
### Coba sendiri
Berapa persen paket yang beratnya kurang dari 10,5 kg?
jawab: 35
satuan: %
keliru: 14 | 14 adalah banyak paketnya. Bagi dengan 40, lalu ubah ke persen.
keliru: 22,5 | Itu baru kelas 6–10. Tambahkan kelas sebelumnya.
bahas: $\frac{14}{40} \times 100\% = 35\%$.
:::

## Jebakan umum | Salah membaca tinggi kurva

:::jebakan
### Tinggi ogive dikira isi kelas
salah: Di 30,5 tingginya 37, jadi kelas 21–30 berisi 37 siswa
benar: Isinya $37 - 20 = 17$ siswa
Tinggi ogive adalah jumlah semua kelas sampai titik itu.
### Titiknya di tengah kelas
salah: Kumulatif 20 digambar di atas 15,5
benar: Kumulatif 20 digambar di atas 20,5
:::

## Cek | Uji pemahamanmu

:::cek
Frekuensi empat kelas berturut-turut 4, 7, 10, dan 5. Frekuensi kumulatif di tepi atas kelas ketiga adalah …

- [ ] 10
- [ ] 17
- [x] 21
- [ ] 26

Petunjuk: Jumlahkan kelas pertama sampai ketiga.
Pembahasan: $4 + 7 + 10 = 21$. Angka 26 adalah jumlah semua kelas.
:::

:::cek
Sebuah ogive "lebih dari" dibuat dari 80 data. Di tepi bawah kelas pertama, tingginya …

- [ ] 0
- [ ] 1
- [ ] 40
- [x] 80

Petunjuk: Berapa data yang lebih besar dari tepi paling kiri?
Pembahasan: Semua data berada di atas tepi bawah kelas pertama, jadi tingginya 80.
:::

:::cek
Satu bagian ogive "kurang dari" mendatar. Artinya …

- [ ] semua data ada di kelas itu
- [x] tidak ada data di kelas itu
- [ ] kelas itu paling banyak isinya
- [ ] frekuensinya sama dengan kelas sebelumnya

Petunjuk: Mendatar berarti jumlahnya tidak bertambah.
Pembahasan: Kalau jumlahnya tidak bertambah, kelas itu kosong. Kelas yang isinya banyak justru membuat ogive curam.
:::
