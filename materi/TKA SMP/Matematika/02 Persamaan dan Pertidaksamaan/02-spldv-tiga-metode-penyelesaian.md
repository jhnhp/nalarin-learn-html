---
judul: Dua Persamaan Sekaligus
soal: 7, 9, 10 | 4, 11, 12, 14 | 5, 11, 12, 15
ringkas: Dua persamaan, dua variabel. Kadang jawabannya satu, kadang tidak ada, dan kadang kamu bahkan tidak perlu mencari keduanya.
pola: tka
skrip: persamaan
lama: spldv-pecahan-dan-kasus-khusus
---
## Peta konsep | Pilih jalan yang paling pendek

| Tanda di soal | Jalan tercepat |
|---|---|
| Ada variabel tanpa koefisien, misalnya $x - 2y = 1$ | [Substitusi](/Kelas9/Matematika/01 Sistem Persamaan Linear Dua Variabel#metode-substitusi-spldv) |
| Koefisiennya sama atau mudah disamakan | [Eliminasi](/Kelas9/Matematika/01 Sistem Persamaan Linear Dua Variabel#metode-eliminasi-spldv) |
| Ada gambar dua garis | [Baca titik potongnya](/Kelas9/Matematika/01 Sistem Persamaan Linear Dua Variabel#metode-grafik-spldv) |
| Yang ditanya $x + y$ atau $x - y$ | Jumlahkan atau kurangkan kedua persamaannya |
| Variabel di penyebut | Misalkan $p = \frac1x$ dan $q = \frac1y$ |
| Penyelesaiannya sudah diketahui, yang dicari $a$ dan $b$ | Masukkan $x$ dan $y$ ke persamaannya |

Banyak penyelesaian terlihat dari [perbandingan koefisiennya](/Kelas9/Matematika/01 Sistem Persamaan Linear Dua Variabel#spldv-bentuk-khusus).

:::svg gambar/tiga-keadaan.svg
Dua garis berpotongan di satu titik, sejajar, atau berimpit.
:::

:::rumus Untuk $a_1x + b_1y = c_1$ dan $a_2x + b_2y = c_2$
Tidak ada penyelesaian (sejajar):
$$\frac{a_1}{a_2} = \frac{b_1}{b_2} \ne \frac{c_1}{c_2}$$
Tak hingga banyak (berimpit):
$$\frac{a_1}{a_2} = \frac{b_1}{b_2} = \frac{c_1}{c_2}$$
Selain itu, tepat satu penyelesaian.
:::

## Bedah contoh soal | Geser satu garis, lihat jawabannya

Garis jingga tetap, yaitu $x + y = 6$. Garis biru bisa kamu atur kemiringan dan titik potongnya dengan sumbu tegak.

:::alat duagaris Di mana keduanya bertemu?
Titik potong adalah satu-satunya pasangan yang memenuhi kedua persamaan.
misi: potong | Buat kedua garis berpotongan di titik (2, 4)
misi: sejajar | Buat sistem yang tidak punya penyelesaian
misi: berimpit | Buat sistem yang penyelesaiannya tak hingga banyak
:::

:::bertahap
### Eliminasi
Tentukan penyelesaian $3x + 2y = 16$ dan $2x - y = 6$.
1. Samakan koefisien $y$. Kalikan persamaan kedua dengan 2: $4x - 2y = 12$.
2. Tanda $y$ berlawanan, jadi **jumlahkan**: $7x = 28$, maka $x = 4$.
3. Masukkan ke persamaan kedua: $8 - y = 6$, maka $y = 2$.
4. Periksa di persamaan pertama: $3 \times 4 + 2 \times 2 = 16$. Cocok.
### Variabel di penyebut
Diketahui $\frac1x + \frac1y = \frac{7}{12}$ dan $\frac1x - \frac1y = \frac{1}{12}$. Tentukan $x$ dan $y$.
1. Misalkan $p = \frac1x$ dan $q = \frac1y$. Jumlahkan: $2p = \frac{8}{12}$, jadi $p = \frac13$.
2. Balikkan untuk mendapat $x =$ [[3]].
3. $q = \frac{7}{12} - \frac{4}{12} = \frac{3}{12}$, jadi $y =$ [[4]].
4. Kalau yang ditanya $x + y$, jawabannya [[7]].
### Langsung ke yang ditanya
Diketahui $5x + 3y = 31$ dan $3x + 5y = 25$. Berapa nilai $x + y$?
jawab: 7
keliru: 56 | Itu $8x + 8y$. Bagi dengan 8.
keliru: 3 | Itu $x - y$. Kali ini jumlahkan kedua persamaannya, jangan dikurangkan.
keliru: 10 | Itu $x \times y$. Yang ditanya jumlahnya.
bahas: Jumlahkan keduanya: $8x + 8y = 56$, jadi $x + y = 7$. Nilai $x$ dan $y$ tidak perlu dicari.
:::

:::contoh Koefisien yang belum diketahui
Sistem $ax + 3y = 14$ dan $2x + by = 2$ punya penyelesaian $x = 4$ dan $y = -2$. Berapa $a$ dan $b$?
1. Masukkan ke persamaan pertama: $4a - 6 = 14$, jadi $a = 5$.
2. Masukkan ke persamaan kedua: $8 - 2b = 2$, jadi $b = 3$.
3. Kalau penyelesaiannya diberikan lewat sistem lain, selesaikan sistem itu dulu.
Jawaban: $a = 5$ dan $b = 3$
:::

:::contoh Sistem tanpa penyelesaian
Berapa nilai $k$ supaya $3x - 2y = 5$ dan $9x + ky = 4$ tidak punya penyelesaian?
1. Perbandingan koefisien $x$ adalah $3 : 9$, jadi persamaan kedua 3 kali yang pertama di ruas kiri.
2. Koefisien $y$ harus ikut 3 kali: $k = 3 \times (-2) = -6$.
3. Periksa ruas kanan: $3 \times 5 = 15$, bukan 4. Garisnya sejajar, tidak berimpit.
Jawaban: $k = -6$
:::

## Jebakan umum | Hampir selesai

:::jebakan
### Mengurangkan suku negatif
salah: $(2x + 3y) - (2x - y) = 2y$
benar: $(2x + 3y) - (2x - y) = 4y$
Mengurangi $-y$ berarti menambah $y$.
### Berhenti di x
salah: Memilih jawaban begitu $x$ ditemukan
benar: Baca lagi: yang ditanya $x$, $y$, atau gabungannya?
Nilai $x$ sering sengaja ditaruh sebagai pilihan yang salah.
### Hanya melihat ruas kiri
salah: Koefisiennya sebanding, jadi pasti tidak ada penyelesaian
benar: Bandingkan juga ruas kanannya
Kalau ruas kanannya ikut sebanding, kedua persamaan itu garis yang sama dan penyelesaiannya tak hingga banyak.
:::

## Latihan berwaktu | Tiga soal, 7,5 menit

:::cek
Sistem $ax + by = 11$ dan $bx + ay = 13$ punya penyelesaian $x = 3$ dan $y = 1$. Berapa $a + b$?
- [ ] 4
- [ ] 5
- [x] 6
- [ ] 24
Petunjuk: Masukkan $x$ dan $y$, lalu jumlahkan kedua persamaannya.
Pembahasan: $3a + b = 11$ dan $a + 3b = 13$. Dijumlahkan menjadi $4a + 4b = 24$, jadi $a + b = 6$.
:::

:::cek
Garis $2x + y = 9$ dan garis $x - y = 3$ berpotongan di titik …
- [ ] (1, 4)
- [x] (4, 1)
- [ ] (3, 3)
- [ ] (5, 2)
Petunjuk: Titiknya harus memenuhi kedua persamaan.
Pembahasan: Jumlahkan: $3x = 12$, jadi $x = 4$ dan $y = 1$. Titik (3, 3) memenuhi persamaan pertama saja, sedangkan (5, 2) memenuhi persamaan kedua saja.
:::

:::cek
Berapa banyak penyelesaian sistem $2x - 6y = 8$ dan $x - 3y = 4$?
- [ ] Tidak ada
- [ ] Tepat satu
- [ ] Tepat dua
- [x] Tak hingga banyak
Petunjuk: Kalikan persamaan kedua dengan 2.
Pembahasan: Persamaan kedua dikali 2 menjadi $2x - 6y = 8$, sama persis dengan yang pertama. Kedua garisnya berimpit.
:::
