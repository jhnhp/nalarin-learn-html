---
judul: Irisan dan Gabungan
soal: 10
ringkas: Yang masuk dua kelompok sekaligus sering terhitung dua kali. Diagram Venn membuatnya terlihat.
pola: matematika
sampul: gambar/dua-simpai.webp
skrip: peluang
---

## Teka-teki | Bola merah masuk ke mana?

![Dua simpai yang bertumpuk di lantai: tiga bola di kiri, empat kubus merah di kanan, dan tiga bola merah di tengah](gambar/dua-simpai.webp)

Simpai biru untuk semua bola. Simpai merah untuk semua benda merah. Bola merah memenuhi kedua syarat, jadi diletakkan di tengah.

:::tebak isi
Berapa benda yang ada di dalam kedua simpai itu seluruhnya?
- * 10
- 13
- 3
terbukti: Tiga bola merah di tengah hanya dihitung sekali.
meleset: Ada 10. Simpai biru berisi 6 dan simpai merah berisi 7, tetapi tiga bola merah jangan dihitung dua kali.
:::

## Cari polanya | Geser isi lingkarannya

:::alat venn Tiga puluh siswa
Angka di luar lingkaran adalah siswa yang tidak suka musik maupun film. Datanya contoh.
misi: lepas | Buat tidak ada siswa yang suka keduanya
misi: semua | Buat setiap siswa suka paling sedikit satu
misi: dalam | Buat semua yang suka film juga suka musik
:::

## Kenapa begitu | Bagian yang bertumpuk

Kalau isi lingkaran kiri dan kanan dijumlahkan, bagian yang bertumpuk ikut terhitung dua kali. Kurangi sekali, supaya setiap siswa terhitung tepat satu kali.

## Rumus dan syaratnya | Arti "dan" serta "atau"

| Sebutan | Artinya | Lambang |
|---|---|---|
| Irisan | $A$ **dan** $B$ sekaligus | $A \cap B$ |
| Gabungan | $A$ **atau** $B$, boleh keduanya | $A \cup B$ |

:::rumus Banyak anggota gabungan
$$n(A \cup B) = n(A) + n(B) - n(A \cap B)$$
:::

Dalam Matematika, "atau" berarti salah satu atau dua-duanya.

## Contoh bertahap | Isi dari tengah

:::bertahap
### Lima puluh siswa
28 siswa ikut klub musik, 23 siswa ikut klub olahraga, dan 9 siswa ikut keduanya. Berapa peluang seorang siswa ikut paling sedikit satu klub?
1. Isi bagian tengah dulu: 9 siswa.
2. Hanya musik $28 - 9 = 19$ siswa, hanya olahraga $23 - 9 = 14$ siswa.
3. Yang ikut paling sedikit satu klub $19 + 9 + 14 = 42$ siswa.
4. Peluangnya $\frac{42}{50} = 0,84$.
### Angka 1 sampai 20
$A$ bilangan genap dan $B$ kelipatan 3. Berapa banyak bilangan yang genap atau kelipatan 3?
1. $n(A) = 10$ dan $n(B) = 6$.
2. Yang genap sekaligus kelipatan 3: 6, 12, 18, jadi $n(A \cap B) =$ [[3]].
3. $n(A \cup B) = 10 + 6 - 3 =$ [[13]].
### Mencari irisannya
Dari 60 orang, 35 bisa berenang, 30 bisa bersepeda, dan 5 tidak bisa berenang maupun bersepeda. Berapa orang yang bisa keduanya?
jawab: 10
satuan: orang
keliru: 5 | $35 + 30 = 65$ dibandingkan dengan 55 orang, bukan 60.
keliru: 65 | 65 adalah jumlah sebelum yang bertumpuk dikurangi.
bahas: Yang bisa paling sedikit satu $60 - 5 = 55$ orang. Jadi yang bisa keduanya $35 + 30 - 55 = 10$ orang.
:::

## Jebakan umum | Salah mengisi lingkaran

:::jebakan
### Lupa mengurangi yang di tengah
salah: 28 ikut musik, jadi yang hanya musik 28
benar: Yang hanya musik $28 - 9 = 19$
### "Atau" dikira hanya salah satu
salah: Yang ikut dua klub tidak termasuk "musik atau olahraga"
benar: Yang ikut dua klub juga termasuk
:::

## Cek | Uji pemahamanmu

:::cek
Diketahui $n(A) = 18$, $n(B) = 15$, dan $n(A \cap B) = 6$. Nilai $n(A \cup B)$ adalah …

- [ ] 33
- [ ] 39
- [ ] 21
- [x] 27

Petunjuk: Jumlahkan, lalu kurangi yang terhitung dua kali.
Pembahasan: $18 + 15 - 6 = 27$. Angka 33 lupa dikurangi.
:::

:::cek
Dari 40 siswa, 22 membawa bekal, 17 membawa payung, dan 5 membawa keduanya. Banyak siswa yang tidak membawa bekal maupun payung adalah …

- [ ] 1
- [ ] 34
- [x] 6
- [ ] 5

Petunjuk: Cari dulu yang membawa paling sedikit satu.
Pembahasan: $22 + 17 - 5 = 34$ siswa membawa paling sedikit satu, jadi sisanya $40 - 34 = 6$.
:::

:::cek
Satu bilangan dipilih dari 1 sampai 10. $A$ bilangan prima dan $B$ bilangan ganjil. Isi $A \cap B$ adalah …

- [x] 3, 5, 7
- [ ] 2, 3, 5, 7
- [ ] 1, 3, 5, 7, 9
- [ ] 1, 2, 3, 5, 7, 9

Petunjuk: Irisan berarti prima dan sekaligus ganjil.
Pembahasan: Bilangan prima sampai 10 adalah 2, 3, 5, 7. Yang ganjil 3, 5, 7. Pilihan terakhir adalah gabungannya.
:::
