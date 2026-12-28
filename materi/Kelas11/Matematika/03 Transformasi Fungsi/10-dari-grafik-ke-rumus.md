---
judul: Membaca Rumus dari Grafik
soal: 12, 17, 18 | 9, 17, 18 | 8, 16, 17, 18
ringkas: Puncak bola dan satu titik lain sudah cukup untuk menulis rumus lintasannya, lalu memperkirakan di mana bola itu jatuh.
pola: matematika
sampul: gambar/voli.webp
skrip: transformasi
---

## Teka-teki | Lintasan bola voli

![Voli pantai: bola melambung melewati net, dan letaknya direkam beberapa kali sehingga tampak melengkung](gambar/voli.webp)

Letak bola direkam beberapa kali. Kalau dihubungkan, titik-titiknya membentuk parabola terbalik.

:::tanya
Bisakah rumus lintasannya ditulis hanya dari rekaman itu?
:::

## Cari polanya | Cocokkan kurvanya

:::alat voli Parabola untuk setiap lemparan
Taruh puncaknya dulu dengan $h$ dan $k$, lalu atur $a$.
misi: umpan | Cocokkan lintasan umpan
misi: servis | Cocokkan lintasan servis pelan
misi: kanan | Cocokkan bola yang datang dari kanan
:::

## Kenapa begitu | Setiap titik membawa petunjuk

:::svg gambar/baca-parabola.svg
Puncaknya memberi $h$ dan $k$. Satu titik lain memberi $a$.
:::

Puncak $y = x^2$ ada di $(0, 0)$. Kalau puncaknya sekarang di $(h, k)$, geserannya pasti sejauh itu. Yang belum diketahui tinggal seberapa kuat grafiknya diregangkan, dan satu titik lain cukup untuk menghitungnya.

## Rumus dan syaratnya | Tiga langkah

:::rumus Dari grafik ke rumus
$$y = a \cdot f(x - h) + k$$

1. Kenali fungsi dasar $f$ dari bentuknya.
2. Baca $h$ dan $k$ dari titik istimewanya: puncak, sudut, atau pangkal.
3. Masukkan satu titik lain, lalu hitung $a$.
:::

Titik hasil pengukuran jarang tepat di satu kurva. Pilih kurva yang paling dekat dengan semua titiknya, dan pakai hanya di sekitar data itu.

## Contoh bertahap | Dari titik ke rumus

:::bertahap
### Lemparan bola
Bola dilempar dari ketinggian 2 m. Titik tertingginya 4 m, pada jarak mendatar 5 m. Di jarak berapa bola menyentuh tanah?
1. Puncaknya $(5, 4)$, jadi $y = a(x - 5)^2 + 4$.
2. Bola mulai di $(0, 2)$: $2 = 25a + 4$, jadi $a = -0,08$.
3. Di tanah $y = 0$: $(x - 5)^2 = \frac{4}{0,08} = 50$.
4. $x = 5 + \sqrt{50} \approx 12,1$ m. Nilai $5 - \sqrt{50}$ negatif, jadi tidak dipakai.
### Grafik berbentuk V
gambar: gambar/grafik-v.svg
Tentukan rumus grafik ini.
1. Sudutnya di $(2, -3)$, jadi $h =$ [[2]] dan $k =$ [[-3]].
2. Grafiknya melewati $(6, 3)$: $3 = a|6 - 2| - 3$, jadi $4a =$ [[6]].
3. $a =$ [[1,5|3/2]], jadi $y = 1,5|x - 2| - 3$.
### Grafik akar
Grafik $y = a\sqrt{x + 1} + 2$ melewati titik $(3, 8)$. Berapa nilai $a$?
jawab: 3
keliru: 4 | Kurangkan 2 dulu dari 8, baru dibagi.
keliru: 1,5 | $\sqrt{3 + 1} = 2$, bukan 4.
bahas: $8 = a\sqrt{4} + 2$, jadi $2a = 6$ dan $a = 3$.
:::

## Jebakan umum | Hampir benar

:::jebakan
### Tanda h tertinggal
salah: Puncak $(-4, 1)$ ditulis $y = a(x - 4)^2 + 1$
benar: Puncak $(-4, 1)$ ditulis $y = a(x + 4)^2 + 1$
### a dianggap selalu 1
salah: Parabola berpuncak di $(0, 0)$ yang melewati $(2, 12)$ adalah $y = x^2$
benar: Parabola berpuncak di $(0, 0)$ yang melewati $(2, 12)$ adalah $y = 3x^2$
Dari $12 = a \times 2^2$, didapat $a = 3$.
:::

## Cek | Uji pemahamanmu

:::cek
Parabola berpuncak di $(3, 2)$ dan melewati $(5, 14)$. Rumusnya …

- [ ] $y = 3(x + 3)^2 + 2$
- [x] $y = 3(x - 3)^2 + 2$
- [ ] $y = 6(x - 3)^2 + 2$
- [ ] $y = (x - 3)^2 + 2$

Petunjuk: Masukkan $(5, 14)$ ke $y = a(x - 3)^2 + 2$.
Pembahasan: $14 = 4a + 2$, jadi $a = 3$.
:::

:::cek
Grafik $y = a\sqrt{x + 2} + 5$ melewati titik $(7, 2)$. Nilai $a$ adalah …

- [x] $-1$
- [ ] 1
- [ ] $-3$
- [ ] $\frac23$

Petunjuk: $\sqrt{7 + 2} = 3$.
Pembahasan: $2 = 3a + 5$, jadi $3a = -3$ dan $a = -1$. Grafiknya terbalik, turun dari pangkalnya di $(-2, 5)$.
:::

:::cek
Air mancur mengikuti $y = -0,5(x - 2)^2 + 2$, dengan $x$ dan $y$ dalam meter. Airnya keluar di $x = 0$. Berapa jarak mendatarnya saat jatuh kembali ke tinggi 0?

- [ ] 2 m
- [ ] 3 m
- [x] 4 m
- [ ] 6 m

Petunjuk: Isi $y = 0$, lalu cari $(x - 2)^2$.
Pembahasan: $0,5(x - 2)^2 = 2$, jadi $(x - 2)^2 = 4$ dan $x = 0$ atau $x = 4$. Puncaknya di tengah, di $x = 2$.
:::
