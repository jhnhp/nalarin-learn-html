---
judul: Kosekan, Sekan, dan Kotangen
ringkas: Papan sepanjang apa yang dibutuhkan untuk naik 1 meter? Jawabannya kebalikan dari sinus.
pola: matematika
sampul: gambar/truk.webp
skrip: trigonometri
---

## Teka-teki | Papan untuk naik 1 meter

![Seorang pekerja menggelindingkan drum di atas papan menuju bak truk](gambar/truk.webp)

Lantai bak truk ini 1 m dari tanah. Drum didorong naik lewat papan yang miringnya bisa dipilih.

:::tebak papan
Papan mana yang lebih panjang?
- * Yang landai
- Yang curam
- Sama saja, karena naiknya sama-sama 1 m
terbukti: Naiknya sama, tetapi papan yang landai menempuh jarak lebih jauh.
meleset: Yang landai. Naiknya sama-sama 1 m, tetapi papannya menempuh jarak mendatar lebih jauh.
:::

## Cari polanya | Landai atau curam

:::alat papan Atur kemiringan papannya
Bandingkan panjang papan dengan sinus sudutnya.
misi: dua | Buat papan yang panjangnya tepat 2 m
misi: sama | Buat jarak mendatarnya tepat 1 m
misi: landai | Buat papan yang lebih panjang dari 3,5 m
:::

Saat sinusnya 0,5, papannya 2 m. Kalau sinusnya makin kecil, papannya makin panjang.

## Kenapa begitu | Pembilang dan penyebutnya bertukar

Sinus adalah tinggi dibagi panjang papan. Yang kamu cari sekarang panjang papan untuk setiap 1 m tinggi, jadi pembagiannya dibalik. Kebalikan sinus ini disebut **kosekan**.

## Rumus dan syaratnya | Tiga kebalikan

:::rumus Kebalikan sinus, kosinus, dan tangen
$$\csc\theta = \frac{1}{\sin\theta} = \frac{\text{miring}}{\text{depan}}$$
$$\sec\theta = \frac{1}{\cos\theta} = \frac{\text{miring}}{\text{samping}}$$
$$\cot\theta = \frac{1}{\tan\theta} = \frac{\text{samping}}{\text{depan}}$$
:::

Penyebutnya tidak boleh nol. Kosekan dan sekan sudut lancip selalu lebih dari 1, karena sisi miring dibagi sisi yang lebih pendek.

:::tips Cara mengingat pasangannya
Tiap pasangan berisi tepat satu nama berawalan "ko": sinus dengan **ko**sekan, **ko**sinus dengan sekan, dan tangen dengan **ko**tangen.
:::

## Contoh bertahap | Balik pecahannya

:::bertahap
### Dari ketiga sisi
Segitiga siku-siku punya sisi depan 9, sisi samping 12, dan sisi miring 15. Tentukan ketiga kebalikannya.
1. $\csc\theta = \frac{15}{9} = \frac53$
2. $\sec\theta = \frac{15}{12} = \frac54$
3. $\cot\theta = \frac{12}{9} = \frac43$
### Dari satu nilai
Sudut $\theta$ lancip dan $\sin\theta = \frac{20}{29}$. Tentukan $\csc\theta$ dan $\cot\theta$.
1. Balik sinusnya: $\csc\theta =$ [[29/20|1,45]].
2. Sisi sampingnya $\sqrt{29^2 - 20^2} =$ [[21]].
3. $\cot\theta =$ [[21/20|1,05]]
### Papan untuk rak
Papan akan menghubungkan lantai dengan rak setinggi 0,8 m. Sudut papannya dibuat supaya $\csc\theta = 2,5$. Berapa panjang papannya?
jawab: 2
satuan: m
keliru: 0,32 | Itu $0,8 : 2,5$. Kosekan adalah panjang papan untuk setiap 1 m tinggi.
keliru: 3,3 | Kosekan dikalikan dengan tingginya, bukan dijumlahkan.
bahas: Setiap 1 m tinggi butuh 2,5 m papan. Jadi panjangnya $0,8 \times 2,5 = 2$ m.
:::

## Jebakan umum | Kebalikan bukan sudutnya

:::jebakan
### Sekan dipasangkan dengan sinus
salah: $\sec\theta = \frac{1}{\sin\theta}$
benar: $\sec\theta = \frac{1}{\cos\theta}$
### Tombol pencari sudut dikira kosekan
salah: Tombol $\sin^{-1}$ di kalkulator menghitung $\csc\theta$
benar: Tombol $\sin^{-1}$ mencari sudutnya
Untuk kosekan, hitung sinusnya, lalu tekan tombol $\frac1x$.
:::

## Cek | Uji pemahamanmu

:::cek
Sudut $\theta$ lancip dan $\cos\theta = \frac{5}{8}$. Nilai $\sec\theta$ adalah …

- [ ] $\frac{3}{8}$
- [ ] $\frac{5}{3}$
- [x] $\frac{8}{5}$
- [ ] $\frac{8}{3}$

Petunjuk: Sekan adalah kebalikan kosinus.
Pembahasan: Pembilang dan penyebutnya ditukar, menjadi $\frac85$.
:::

:::cek
Nilai yang tidak mungkin untuk $\csc\theta$ dengan $\theta$ lancip adalah …

- [ ] 1,2
- [ ] 2
- [ ] 15
- [x] 0,7

Petunjuk: Bandingkan panjang sisi miring dan sisi depan.
Pembahasan: Sisi miring lebih panjang daripada sisi depan, jadi hasil baginya lebih dari 1.
:::

:::cek
Kalau $\tan\theta = 0,25$, nilai $\cot\theta$ adalah …

- [ ] 0,75
- [x] 4
- [ ] 2,5
- [ ] $-0,25$

Petunjuk: Hitung $1 : 0,25$.
Pembahasan: $\cot\theta = \frac{1}{0,25} = 4$. Angka 0,75 berasal dari $1 - 0,25$.
:::
