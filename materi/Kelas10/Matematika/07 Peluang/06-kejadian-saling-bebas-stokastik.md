---
judul: "Dan": Mengalikan Peluang
soal: 11, 13, 19, 20
ringkas: Mendapat dua lampu hijau berturut-turut lebih jarang daripada satu. Seberapa jarang, bisa dihitung dengan perkalian.
pola: matematika
sampul: gambar/dua-lampu.webp
skrip: peluang
---

## Teka-teki | Dua lampu hijau berturut-turut

![Jalan lurus dengan dua lampu lalu lintas: yang dekat hijau, yang jauh merah](gambar/dua-lampu.webp)

Di jalan ini ada dua lampu lalu lintas yang bekerja sendiri-sendiri. Setiap lampu punya peluang $\frac12$ untuk hijau saat kamu tiba.

:::tebak dua-hijau
Berapa peluang keduanya hijau?
- $\frac12$
- * $\frac14$
- 1
terbukti: Separuh dari yang lolos lampu pertama.
meleset: Peluangnya $\frac14$. Dari separuh perjalanan yang lolos lampu pertama, hanya separuhnya lolos lampu kedua.
:::

## Cari polanya | Peluang sebagai luas

:::alat luas Dua lampu dalam satu persegi
Luas daerah hijau adalah peluang keduanya hijau.
misi: seperempat | Buat peluang keduanya hijau tepat 0,25
misi: duabelas | Buat peluang keduanya hijau tepat 0,12
misi: tepat | Buat peluang tepat satu lampu hijau lebih dari 0,8
:::

## Kenapa begitu | Sebagian dari sebagian

Lebar daerah hijau adalah peluang lampu pertama, dan tingginya peluang lampu kedua. Luasnya hasil kali keduanya. Ini berlaku karena hasil lampu pertama tidak mengubah peluang lampu kedua.

Dua kejadian seperti itu disebut **saling bebas**.

## Rumus dan syaratnya | Hanya kalau saling bebas

:::rumus Aturan perkalian
$$P(A \cap B) = P(A) \times P(B)$$
:::

| Contoh | Saling bebas? |
|---|---|
| Koin dan dadu yang dilempar bersama | Ya |
| Dua kali melempar dadu yang sama | Ya |
| Dua kali mengambil bola, dan bola pertama dikembalikan | Ya |
| Dua kali mengambil bola tanpa dikembalikan | Tidak |

**Tepat satu** berarti "pertama saja" atau "kedua saja". Kedua kemungkinan itu saling lepas, jadi peluangnya dijumlahkan.

## Contoh bertahap | Kalikan, lalu jumlahkan kalau perlu

:::bertahap
### Koin dan dadu
Berapa peluang muncul gambar dan angka genap?
1. $P(\text{gambar}) = \frac12$ dan $P(\text{genap}) = \frac36 = \frac12$.
2. Koin dan dadu saling bebas, jadi kalikan.
3. $\frac12 \times \frac12 = \frac14$
### Dua pemain
Peluang Dewi memasukkan bola 0,7 dan Raka 0,5. Keduanya melempar sekali.
1. Keduanya masuk: $0,7 \times 0,5 =$ [[0,35]].
2. Hanya Dewi yang masuk: $0,7 \times 0,5 =$ [[0,35]].
3. Hanya Raka yang masuk: $0,3 \times 0,5 =$ [[0,15]].
4. Tepat satu yang masuk: $0,35 + 0,15 =$ [[0,5]].
### Bola yang dikembalikan
Kantong berisi 4 bola merah dan 6 bola putih. Satu bola diambil, dikembalikan, lalu diambil lagi satu. Berapa peluang keduanya merah?
jawab: 0,16|4/25|16/100
keliru: 0,8 | Peluangnya dikalikan, bukan dijumlahkan.
keliru: 0,4 | Itu baru peluang untuk satu kali pengambilan.
bahas: $0,4 \times 0,4 = 0,16$, atau $\frac{4}{25}$.
:::

## Jebakan umum | Kapan dikali, kapan dijumlah

:::jebakan
### "Dan" dijumlahkan
salah: Peluang keduanya hijau adalah $\frac12$ ditambah $\frac12$, jadi pasti hijau
benar: $P(\text{keduanya hijau}) = \frac12 \times \frac12 = \frac14$
Memenuhi dua syarat sekaligus tidak mungkin lebih mudah daripada memenuhi satu syarat.
### Saling bebas dikira saling lepas
salah: Dua lemparan dadu saling lepas
benar: Dua lemparan dadu saling bebas
Saling lepas berarti tidak mungkin terjadi bersama. Dua lemparan jelas bisa sama-sama 6.
:::

## Cek | Uji pemahamanmu

:::cek
Dua dadu dilempar. Peluang dadu pertama ganjil dan dadu kedua lebih dari 4 adalah …

- [ ] $\frac56$
- [x] $\frac16$
- [ ] $\frac14$
- [ ] $\frac13$

Petunjuk: Hitung peluang setiap dadu, lalu kalikan.
Pembahasan: $\frac12 \times \frac13 = \frac16$. Jawaban $\frac56$ muncul kalau dijumlahkan.
:::

:::cek
Peluang mesin A rusak 0,1 dan mesin B rusak 0,2, saling bebas. Peluang keduanya tidak rusak adalah …

- [ ] 0,02
- [ ] 0,98
- [ ] 0,7
- [x] 0,72

Petunjuk: Peluang tidak rusaknya 0,9 dan 0,8.
Pembahasan: $0,9 \times 0,8 = 0,72$. Angka 0,98 berasal dari $1 - 0,02$, yaitu kebalikan dari "keduanya rusak".
:::

:::cek
Peluang hujan hari Sabtu 0,4 dan hari Minggu 0,5, saling bebas. Peluang hujan tepat di satu hari adalah …

- [x] 0,5
- [ ] 0,2
- [ ] 0,9
- [ ] 0,7

Petunjuk: Jumlahkan "Sabtu saja" dan "Minggu saja".
Pembahasan: $0,4 \times 0,5 + 0,6 \times 0,5 = 0,2 + 0,3 = 0,5$. Angka 0,7 adalah peluang hujan paling sedikit satu hari.
:::
