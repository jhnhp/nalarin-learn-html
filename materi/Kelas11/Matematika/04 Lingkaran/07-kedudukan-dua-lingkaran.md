---
judul: Garis Singgung Persekutuan
soal: 11, 12, 15, 19, 20 | 6, 14 | 13, 14, 19, 20
ringkas: Sabuk di antara dua rol adalah garis singgung keduanya. Panjangnya dihitung dengan satu segitiga siku-siku.
pola: matematika
sampul: gambar/ban.webp
skrip: lingkaran
---

## Teka-teki | Sabuk di gudang

![Ban berjalan yang melingkari satu rol besar dan satu rol kecil, membawa tiga kardus](gambar/ban.webp)

Sabuk ini melingkari dua rol yang ukurannya berbeda. Bandingkan bagian sabuk yang lurus dengan jarak kedua porosnya.

:::tebak sabuk
Bagian mana yang lebih panjang?
- * Jarak porosnya, sedikit
- Bagian lurus sabuknya, sedikit
- Keduanya sama panjang
terbukti: Keduanya sisi segitiga siku-siku, dan jarak poros sisi miringnya.
meleset: Jarak porosnya sedikit lebih panjang, karena menjadi sisi miring sebuah segitiga siku-siku.
:::

## Cari polanya | Pasang sabuknya

:::alat sabuk Sabuk lurus dan sabuk menyilang
Tampilkan segitiga bantunya, lalu ubah ukuran rol.
misi: sama | Buat sabuk lurus sama panjang dengan jarak porosnya
misi: duabelas | Pasang sabuk menyilang yang bagian lurusnya 12 cm
misi: habis | Dekatkan rolnya sampai sabuk menyilang tidak punya bagian lurus
:::

## Kenapa begitu | Geser sampai lewat pusat

:::svg gambar/geser-singgung.svg
Garis putus-putus hijau sejajar dan sama panjang dengan garis singgungnya.
:::

Geser garis singgung itu sampai lewat pusat lingkaran kecil. Terbentuk segitiga siku-siku dengan sisi miring $d$, yaitu jarak kedua pusat. Kaki birunya $R - r$ untuk sabuk lurus, dan $R + r$ untuk sabuk menyilang.

## Rumus dan syaratnya | Selisih atau jumlah

:::rumus Garis singgung persekutuan
Luar, seperti sabuk lurus:

$$s = \sqrt{d^2 - (R - r)^2}$$

Dalam, seperti sabuk menyilang:

$$g = \sqrt{d^2 - (R + r)^2}$$
:::

Banyaknya bergantung pada letak kedua lingkaran.

:::alat dua-lingkaran Dekatkan kedua lingkaran
Jari-jarinya 5 cm dan 3 cm. Garis hijau di luar, dan garis jingga lewat di antara keduanya.
misi: empat | Buat empat garis singgung persekutuan
misi: tiga | Buat tepat tiga garis
misi: satu | Buat tepat satu garis
misi: nol | Buat kedua lingkaran tanpa garis singgung persekutuan
:::

| Kedudukan | Jarak pusat $d$ | Banyak garis |
|---|---|:--:|
| Saling lepas | lebih dari $R + r$ | 4 |
| Bersinggungan di luar | sama dengan $R + r$ | 3 |
| Berpotongan | di antara $R - r$ dan $R + r$ | 2 |
| Bersinggungan di dalam | sama dengan $R - r$ | 1 |
| Satu di dalam yang lain | kurang dari $R - r$ | 0 |

## Contoh bertahap | Pilih kakinya dulu

:::bertahap
### Sabuk lurus
Dua rol berjari-jari 11 cm dan 2 cm. Jarak porosnya 41 cm. Berapa panjang bagian lurus sabuknya?
1. Sabuknya lurus, jadi pakai selisih: $R - r = 9$ cm.
2. $s^2 = 41^2 - 9^2 = 1.600$
3. $s = 40$ cm
### Sabuk menyilang
Dua rol berjari-jari 7 cm dan 2 cm. Jarak porosnya 15 cm, dan sabuknya menyilang.
1. Pakai jumlah: $R + r =$ [[9]] cm.
2. $g^2 = 15^2 - 9^2 =$ [[144]]
3. $g =$ [[12]] cm
### Mencari jarak porosnya
Garis singgung persekutuan luar dua lingkaran panjangnya 35 cm. Jari-jarinya 14 cm dan 2 cm. Berapa jarak kedua pusatnya?
jawab: 37
satuan: cm
keliru: 38,5 | Itu memakai $R + r$. Garis singgung luar memakai selisihnya.
keliru: 32,9 | $d$ sisi miring, jadi kuadratnya dijumlahkan.
bahas: $R - r = 12$ cm, jadi $d = \sqrt{35^2 + 12^2} = 37$ cm.
:::

## Jebakan umum | Tertukar dan terlupa

:::jebakan
### Selisih dan jumlah tertukar
salah: Sabuk menyilang memakai $R - r$
benar: Sabuk menyilang memakai $R + r$
Sabuk itu lewat di antara kedua rol, jadi kedua jari-jarinya disambung.
### Memasukkan diameter
salah: Rol berdiameter 14 cm dan 4 cm, jadi $R - r = 10$ cm
benar: $R - r = 7 - 2 = 5$ cm
:::

## Cek | Uji pemahamanmu

:::cek
Dua lingkaran berjari-jari 15 cm dan 3 cm. Jarak pusatnya 20 cm. Panjang garis singgung persekutuan luarnya …

- [ ] 8 cm
- [x] 16 cm
- [ ] 23,3 cm
- [ ] 8,7 cm

Petunjuk: Luar berarti selisih jari-jarinya.
Pembahasan: $R - r = 12$ cm, jadi $\sqrt{20^2 - 12^2} = 16$ cm. Panjang 8,7 cm memakai $R + r$, yaitu garis singgung dalamnya.
:::

:::cek
Dua lingkaran berjari-jari 6 cm dan 4 cm. Jarak kedua pusatnya 10 cm. Banyak garis singgung persekutuannya …

- [ ] 1
- [ ] 2
- [x] 3
- [ ] 4

Petunjuk: Bandingkan jarak pusatnya dengan $R + r$.
Pembahasan: $6 + 4 = 10$, jadi keduanya bersinggungan di luar. Ada dua garis di luar dan satu garis di titik singgungnya.
:::

:::cek
Garis singgung persekutuan dalam dua lingkaran panjangnya 21 cm, dan jarak pusatnya 29 cm. Jari-jari lingkaran besar 12 cm. Jari-jari lingkaran kecilnya …

- [x] 8 cm
- [ ] 20 cm
- [ ] 32 cm
- [ ] 9 cm

Petunjuk: Cari dulu $R + r$ dengan Pythagoras.
Pembahasan: $R + r = \sqrt{29^2 - 21^2} = 20$ cm, jadi $r = 20 - 12 = 8$ cm. Angka 20 masih jumlah keduanya.
:::
