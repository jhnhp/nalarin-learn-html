---
judul: Persamaan Lingkaran
soal: | 2, 3 | 3, 4
ringkas: Persamaan lingkaran adalah rumus jarak. Semua titiknya berjarak r dari pusat.
pola: matematika
sampul: gambar/menara.webp
skrip: lingkaran
lama: persamaan-lingkaran-pusat-ab
---

## Teka-teki | Satu menara untuk tiga kampung

![Menara sinyal merah putih di bukit kecil. Rumah-rumah kampung tampak di kiri dan kanannya](gambar/menara.webp)

Sebuah menara menjangkau 5 km ke segala arah. Ada tiga kampung di sekitarnya, dan dua yang terjauh terpisah hampir 9 km.

:::tebak menara
Cukupkah satu menara untuk ketiga kampung itu?
- * Cukup, asal letaknya tepat
- Tidak, 9 km lebih dari 5 km
- Tidak, satu menara untuk satu kampung
terbukti: Yang dihitung jarak tiap kampung ke menara, bukan jarak antarkampung.
meleset: Cukup. Kalau menaranya kira-kira di tengah, tidak ada kampung yang lebih dari 5 km jauhnya.
:::

:::info Pengayaan
Pelajaran ini dan tiga pelajaran berikutnya tidak ada di buku Kelas 11 Edisi Revisi. Isinya bekal untuk paket kuis 2 dan 3, serta [TKA Matematika Tingkat Lanjut](/TKA SMA/Matematika Tingkat Lanjut/06 Lingkaran#persamaan-dasar-lingkaran).
:::

## Cari polanya | Pindahkan menaranya

:::alat menara Jangkauan menara di peta
Satu petak 1 km. Perhatikan persamaannya saat pusat dan jari-jarinya berubah.
misi: asal | Buat persamaan $x^2 + y^2 = 9$
misi: target | Buat persamaan $(x + 2)^2 + (y - 1)^2 = 9$
misi: semua | Jangkau ketiga kampung dengan jari-jari 5 km
:::

## Kenapa begitu | Pythagoras di bidang koordinat

:::svg gambar/jarak-titik.svg
Kaki segitiganya $x - a$ dan $y - b$. Sisi miringnya $r$.
:::

Titik $(x, y)$ ada di lingkaran kalau jaraknya ke pusat $(a, b)$ tepat $r$. Teorema Pythagoras langsung memberi persamaannya.

## Rumus dan syaratnya | Pusat dan jari-jari

:::rumus Lingkaran berpusat di (a, b)
$$(x - a)^2 + (y - b)^2 = r^2$$

Kalau pusatnya titik asal $(0, 0)$:

$$x^2 + y^2 = r^2$$
:::

## Contoh bertahap | Cari pusatnya dulu

:::bertahap
### Pusat dan jari-jari diketahui
Tulis persamaan lingkaran yang berpusat di $(2, -3)$ dan berjari-jari 5.
1. $a = 2$ dan $b = -3$, jadi kurungnya $(x - 2)$ dan $(y + 3)$.
2. $r^2 = 5^2 = 25$
3. $(x - 2)^2 + (y + 3)^2 = 25$
### Pusat dan satu titik diketahui
Lingkaran berpusat di $(-1, 4)$ melalui titik $(4, -8)$.
1. Selisih $x$-nya $4 - (-1) =$ [[5]], dan selisih $y$-nya $-8 - 4 =$ [[-12]].
2. $r^2 = 5^2 + (-12)^2 =$ [[169]]
3. $(x + 1)^2 + (y - 4)^2 = 169$
### Kedua ujung diameternya diketahui
Titik $(1, -2)$ dan $(5, 4)$ adalah ujung-ujung sebuah diameter. Berapa $r^2$ pada persamaan lingkarannya?
jawab: 13
keliru: 52 | Itu kuadrat diameternya. Jari-jari dihitung dari titik tengahnya.
keliru: 26 | Kuadrat jari-jari seperempat kuadrat diameter, bukan setengahnya.
bahas: Pusatnya di tengah, yaitu $(3, 1)$. Jaraknya ke $(5, 4)$ memberi $r^2 = 2^2 + 3^2 = 13$.
:::

## Jebakan umum | Tanda dan kuadrat

:::jebakan
### Tanda pusatnya tidak dibalik
salah: $(x + 2)^2 + (y - 1)^2 = 9$ berpusat di $(2, -1)$
benar: Pusatnya $(-2, 1)$, karena $x + 2 = x - (-2)$
### Ruas kanan dikira jari-jari
salah: $x^2 + y^2 = 36$ berjari-jari 36
benar: $r^2 = 36$, jadi $r = 6$
:::

## Cek | Uji pemahamanmu

:::cek
Pusat dan jari-jari lingkaran $(x + 6)^2 + (y - 2)^2 = 81$ adalah …

- [ ] $(6, -2)$ dan 9
- [x] $(-6, 2)$ dan 9
- [ ] $(-6, 2)$ dan 81
- [ ] $(6, -2)$ dan 81

Petunjuk: Tulis $x + 6$ sebagai $x - (-6)$.
Pembahasan: $a = -6$, $b = 2$, dan $r = \sqrt{81} = 9$.
:::

:::cek
Lingkaran berpusat di titik asal melalui titik $(9, -12)$. Persamaannya …

- [ ] $x^2 + y^2 = 15$
- [ ] $x^2 + y^2 = 21$
- [x] $x^2 + y^2 = 225$
- [ ] $x^2 + y^2 = 441$

Petunjuk: Masukkan koordinat titiknya ke $x^2 + y^2$.
Pembahasan: $9^2 + (-12)^2 = 81 + 144 = 225$. Angka 15 adalah jari-jarinya, bukan kuadratnya.
:::

:::cek
Sebuah lingkaran berpusat di $(4, 3)$ dan menyinggung sumbu $x$. Persamaannya …

- [x] $(x - 4)^2 + (y - 3)^2 = 9$
- [ ] $(x - 4)^2 + (y - 3)^2 = 16$
- [ ] $(x - 4)^2 + (y - 3)^2 = 25$
- [ ] $(x + 4)^2 + (y + 3)^2 = 9$

Petunjuk: Seberapa jauh pusatnya dari sumbu $x$?
Pembahasan: Pusatnya 3 satuan di atas sumbu $x$, jadi $r = 3$. Kalau $r^2 = 16$, lingkarannya menyinggung sumbu $y$.
:::
