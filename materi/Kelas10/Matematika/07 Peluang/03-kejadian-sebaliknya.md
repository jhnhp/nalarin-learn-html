---
judul: Kejadian Sebaliknya
soal: 4
ringkas: Kadang yang ditanyakan sulit dihitung, tetapi yang tidak ditanyakan sangat mudah.
pola: matematika
sampul: gambar/roda-putar.webp
skrip: peluang
---

## Teka-teki | Jangan sampai kena zonk

![Roda putar berisi delapan bagian; satu bagian merah bertuliskan zonk](gambar/roda-putar.webp)

Roda ini punya delapan bagian yang sama besar. Hanya satu yang zonk.

:::tanya
Mana yang lebih cepat dihitung: bagian yang berhadiah, atau bagian yang zonk?
:::

## Cari polanya | Tambah bagian zonknya

:::alat roda Dua peluang yang selalu bersama
misi: seperempat | Buat peluang zonk $\frac14$
misi: sama | Buat zonk dan bukan zonk sama mungkin
misi: pasti | Buat kamu pasti mendapat hadiah
:::

Perhatikan kotak terakhir: jumlah kedua peluangnya selalu 1.

## Kenapa begitu | Tidak ada pilihan ketiga

Setiap putaran pasti berhenti di zonk atau di hadiah, dan tidak mungkin keduanya. Jadi semua bagian roda terbagi habis untuk dua kejadian itu.

## Rumus dan syaratnya | Satu dikurangi lawannya

:::rumus Peluang kejadian sebaliknya
$$P(\text{bukan } A) = 1 - P(A)$$
:::

Cara ini paling berguna kalau pertanyaannya memuat kata "tidak", "bukan", atau "paling sedikit".

| Kejadian | Kejadian sebaliknya |
|---|---|
| Lebih dari 4 | 4 atau kurang |
| Paling sedikit satu angka 6 | Tidak ada angka 6 |
| Semua lampu menyala | Paling sedikit satu lampu mati |

## Contoh bertahap | Hitung yang lebih sedikit

:::bertahap
### Bukan pasangan satu
Dua dadu dilempar. Berapa peluang hasilnya bukan (1, 1)?
1. Yang tidak diinginkan hanya satu hasil dari 36.
2. Peluangnya $\frac{1}{36}$.
3. Peluang sebaliknya $1 - \frac{1}{36} = \frac{35}{36}$.
### Jumlah paling sedikit 4
Dua dadu dilempar. Berapa peluang jumlahnya paling sedikit 4?
1. Kebalikannya: jumlahnya 2 atau 3. Banyak caranya [[3]].
2. Cara yang diinginkan $36 - 3 =$ [[33]].
3. Peluangnya $\frac{33}{36} = \frac{11}{12}$, jadi pembilangnya setelah disederhanakan [[11]].
### Lampu yang baik
Peluang sebuah lampu rusak 0,04. Dari 500 lampu, berapa yang diharapkan tidak rusak?
jawab: 480
satuan: lampu
keliru: 20 | 20 adalah lampu yang diharapkan rusak.
keliru: 0,96 | 0,96 adalah peluangnya. Kalikan dengan 500.
bahas: $P(\text{tidak rusak}) = 1 - 0,04 = 0,96$, jadi $500 \times 0,96 = 480$ lampu.
:::

## Jebakan umum | Lawan yang keliru

:::jebakan
### Lawan dari "semua"
salah: Lawan dari "semua lampu menyala" adalah "semua lampu mati"
benar: Lawannya "paling sedikit satu lampu mati"
### Batasnya hilang
salah: Lawan dari "lebih dari 4" adalah "kurang dari 4"
benar: Lawannya "4 atau kurang"
Kalau angka 4 tidak masuk ke mana-mana, jumlah kedua peluangnya bukan 1.
:::

## Cek | Uji pemahamanmu

:::cek
Peluang sebuah kereta terlambat 0,15. Peluang kereta itu tidak terlambat adalah …

- [ ] 0,15
- [x] 0,85
- [ ] 1,15
- [ ] 0,5

Petunjuk: Jumlah kedua peluangnya 1.
Pembahasan: $1 - 0,15 = 0,85$.
:::

:::cek
Lawan dari kejadian "paling sedikit dua siswa hadir" adalah …

- [ ] paling banyak dua siswa hadir
- [ ] tepat dua siswa hadir
- [ ] tidak ada siswa yang hadir
- [x] paling banyak satu siswa hadir

Petunjuk: Paling sedikit dua berarti 2, 3, 4, dan seterusnya.
Pembahasan: Yang tersisa adalah 0 atau 1 siswa, yaitu paling banyak satu.
:::

:::cek
Satu kartu diambil dari 52 kartu remi. Peluang yang terambil bukan kartu bergambar (J, Q, K) adalah …

- [ ] $\frac{3}{13}$
- [ ] $\frac{12}{13}$
- [x] $\frac{10}{13}$
- [ ] $\frac{1}{13}$

Petunjuk: Kartu bergambar ada 12.
Pembahasan: $1 - \frac{12}{52} = \frac{40}{52} = \frac{10}{13}$. Jawaban $\frac{3}{13}$ adalah peluang kartu bergambar.
:::
