---
judul: Barisan Geometri
soal: 2, 3, 8
ringkas: Lipat selembar kertas, lalu lipat lagi. Pada lipatan ke-23, tebalnya sudah melebihi gedung tertinggi di dunia.
pola: matematika
sampul: gambar/kertas-lipat.webp
skrip: barisan
lama: suku-tengah-sisipan-geometri
---

## Teka-teki | Kertas yang dilipat terus

![Kertas biru dengan bekas lipatan, dan kertas serupa yang sudah terlipat tebal](gambar/kertas-lipat.webp)

Setiap kali kertas dilipat, banyak lapisnya menjadi dua kali semula. Tebal selembar kertas kira-kira 0,1 mm.

:::tanya
Andaikan kertasnya bisa dilipat 14 kali, setebal apa jadinya?
:::

## Cari polanya | Lipat satu per satu

:::alat lipat Lipat kertasnya
Kertas sungguhan sulit dilipat lebih dari 7 kali. Di sini bisa.
misi: seratus | Cari lipatan pertama yang lapisannya lebih dari 100
misi: meter | Cari lipatan pertama yang tebalnya lebih dari 1 meter
:::

## Kenapa begitu | Pengalinya tetap

:::alat rasio Ubah pengalinya
Setiap suku adalah suku sebelumnya dikali rasio.
misi: tujuhlapan | Dengan rasio 2, buat suku ke-6 bernilai 160
misi: turun | Dengan rasio kurang dari 1, buat suku ke-6 bernilai 3
misi: tetap | Cari rasio yang membuat semua suku sama
:::

Pengali yang tetap itu disebut **rasio**. Suku ke-6 sudah dikali rasio sebanyak 5 kali, satu kali lebih sedikit dari nomornya.

## Rumus dan syaratnya | Suku ke-n

:::rumus Barisan geometri
$$U_n = a \times r^{n-1} \qquad r = \frac{U_2}{U_1}$$

Rasio harus sama di sepanjang barisan, dan $a$ serta $r$ tidak boleh nol.
:::

Kalau dua suku berjauhan diketahui, bagilah: $\frac{U_6}{U_3} = r^3$. Untuk tiga suku berurutan, kuadrat suku tengah sama dengan hasil kali tetangganya: $U_2^2 = U_1 \times U_3$.

## Contoh bertahap | Bagi, lalu akarkan

:::bertahap
### Langsung ke rumus
Tentukan suku ke-7 dari 5, 10, 20, 40, …
1. $a = 5$ dan $r = \frac{10}{5} = 2$.
2. $U_7 = 5 \times 2^6 = 5 \times 64$.
3. Jadi $U_7 = 320$.
### Dua suku diketahui
Suku ke-3 adalah 45 dan suku ke-6 adalah 1.215. Tentukan suku ke-5.
1. $r^3 = \frac{1.215}{45} =$ [[27]].
2. Jadi $r =$ [[3]].
3. $U_5 = U_6 : r =$ [[405]].
### Suku tengah
Bilangan 4, $x$, dan 49 membentuk barisan geometri dengan suku positif. Berapa nilai $x$?
jawab: 14
keliru: 26,5 | Itu rata-ratanya, yaitu suku tengah aritmetika.
keliru: 196 | 196 adalah $x^2$. Akarkan dulu.
bahas: $x^2 = 4 \times 49 = 196$, jadi $x = 14$.
:::

:::info Catatan buku
Halaman 47 menghitung bakteri setelah 10 pembelahan sebagai $U_{10}$. Kalau $U_1$ adalah keadaan awal, sesudah 10 pembelahan yang dicari adalah $U_{11}$.
:::

## Jebakan umum | Dikali atau ditambah

:::jebakan
### Rasio dihitung dengan mengurangkan
salah: 6, 18, 54, … rasionya 12
benar: 6, 18, 54, … rasionya 3
### Pangkatnya kelebihan satu
salah: Suku ke-4 dari 7, 14, 28, … adalah $7 \times 2^4$
benar: Suku ke-4 dari 7, 14, 28, … adalah $7 \times 2^3$
:::

## Cek | Uji pemahamanmu

:::cek
Rasio barisan 81, 54, 36, 24, … adalah …

- [ ] $-27$
- [ ] $\frac32$
- [ ] $\frac13$
- [x] $\frac23$

Petunjuk: Bagi suku kedua dengan suku pertama.
Pembahasan: $\frac{54}{81} = \frac23$. Sukunya makin kecil, jadi rasionya kurang dari 1.
:::

:::cek
Suku ke-5 dari 3, 6, 12, … adalah …

- [ ] 96
- [x] 48
- [ ] 24
- [ ] 15

Petunjuk: Dari suku pertama, dikali rasio 4 kali.
Pembahasan: $3 \times 2^4 = 48$.
:::

:::cek
Suku ke-2 barisan geometri adalah 20 dan suku ke-4 adalah 500. Kalau rasionya positif, suku pertamanya adalah …

- [ ] 5
- [ ] 10
- [x] 4
- [ ] 100

Petunjuk: $\frac{U_4}{U_2} = r^2$.
Pembahasan: $r^2 = 25$, jadi $r = 5$ dan $a = \frac{20}{5} = 4$.
:::
