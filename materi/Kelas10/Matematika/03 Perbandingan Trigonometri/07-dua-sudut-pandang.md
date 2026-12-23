---
judul: Dua Sudut Pandang
soal: 15, 16, 17, 18
ringkas: Lebar sungai bisa diukur tanpa menyeberang. Cukup berjalan di tepinya dan mengukur satu sudut.
pola: matematika
sampul: gambar/sungai.webp
skrip: trigonometri
---

## Teka-teki | Mengukur sungai tanpa menyeberang

![Seorang anak berjalan di tepi sungai menjauhi bendera merah. Di seberang bendera ada pohon besar](gambar/sungai.webp)

Bendera merah ditancapkan tepat di seberang pohon. Dari bendera, kamu berjalan menyusuri tepi sungai sambil terus melihat pohon itu.

:::tebak berhenti
Kapan jarak jalanmu sama dengan lebar sungai?
- Saat sudutnya 30°
- * Saat sudutnya 45°
- Saat sudutnya 60°
terbukti: Tangen 45° adalah 1, jadi kedua sisinya sama panjang.
meleset: Saat 45°. Segitiganya menjadi sama kaki, karena tangen 45° adalah 1.
:::

## Cari polanya | Ukur dari beberapa tempat

:::alat sungai Berjalan dan membidik
Berhenti di mana saja, lalu tekan tombol ukur.
misi: empatlima | Ukur tepat dari tempat yang sudutnya 45°
misi: tiga | Ukur dari tiga tempat. Apakah hasilnya sama?
:::

Setiap tempat memberi sudut yang berbeda, tetapi lebar sungainya selalu sama.

## Kenapa begitu | Dua segitiga, satu sisi bersama

Kadang satu segitiga tidak cukup. Dua sudut pandang membuat dua segitiga siku-siku, dan keduanya punya satu sisi yang sama. Hitung satu per satu, lalu jumlahkan atau kurangkan.

:::alat dua-titik Mendekati tugu
Di sini tinggi tugunya sama untuk kedua segitiga.
misi: enampuluh | Pasang P di 30° dan Q di 60°
misi: empatlima | Pasang P di 30° dan Q di 45°
:::

## Rumus dan syaratnya | Cari sisi yang bersama

| Yang berubah | Sisi bersama | Yang dikurangkan |
|---|---|---|
| Dua benda bertumpuk, dilihat dari satu tempat | jaraknya | dua tinggi |
| Satu benda, dilihat dari dua tempat | tingginya | dua jarak |

Cara ini berlaku kalau semuanya berada di satu bidang tegak dan tanahnya datar.

## Contoh bertahap | Hitung dua kali, lalu kurangkan

:::bertahap
### Papan nama di atas gedung
Dari jarak 24 m, atap gedung terlihat dengan sudut elevasi 30°. Puncak papan nama di atas atap itu terlihat dengan sudut elevasi 45°. Berapa tinggi papan namanya?
1. Tinggi atap $24 \times \tan 30^\circ = 8\sqrt3$ m.
2. Tinggi sampai puncak papan $24 \times \tan 45^\circ = 24$ m.
3. Tinggi papan $24 - 8\sqrt3$, atau kira-kira 10,1 m.
### Perahu yang mendekat
Dari tebing setinggi 45 m, sudut depresi sebuah perahu berubah dari 30° menjadi 60°. Berapa jauh perahu itu bergerak?
1. Jarak awal $\frac{45}{\tan 30^\circ} = 45\sqrt3$ m.
2. Jarak akhir $\frac{45}{\tan 60^\circ} = \frac{45}{\sqrt3} = a\sqrt3$ dengan $a =$ [[15]].
3. Perahu bergerak $45\sqrt3 - 15\sqrt3 = b\sqrt3$ dengan $b =$ [[30]].
4. Kira-kira [[52|51,96|51,9]] m.
### Garis pandang di seberang sungai
Dari titik A tepat di seberang pohon B, kamu berjalan 15 m di tepi sungai ke titik C. Sudut di C 45°. Berapa jarak C ke pohon, dibulatkan ke satu desimal?
jawab: 21,2
satuan: m
keliru: 15 | Itu lebar sungainya. Yang ditanyakan garis miringnya.
keliru: 10,6 | $15$ adalah sisi samping, jadi dibagi $\cos 45^\circ$, bukan dikalikan.
bahas: $\cos 45^\circ = \frac{15}{BC}$, jadi $BC = \frac{15}{\cos 45^\circ} = 15\sqrt2 \approx 21,2$ m.
:::

## Jebakan umum | Sudut tidak bisa dikurangkan

:::jebakan
### Mengurangkan sudutnya
salah: Tinggi papan $= 24 \times \tan(45^\circ - 30^\circ)$
benar: Tinggi papan $= 24 \times \tan 45^\circ - 24 \times \tan 30^\circ$
Yang dikurangkan adalah panjangnya, setelah masing-masing dihitung.
### Mengira sudut dua kali berarti jarak setengah
salah: Sudutnya dari 30° menjadi 60°, jadi jaraknya tinggal setengah
benar: Jaraknya tinggal sepertiga, dari $45\sqrt3$ m menjadi $15\sqrt3$ m
:::

## Cek | Uji pemahamanmu

:::cek
Dari titik A tepat di seberang pohon B, Lia berjalan 18 m di tepi sungai ke C. Garis pandang dari C ke B membentuk sudut 30° dengan tepi sungai. Lebar sungai itu adalah …

- [ ] 9 m
- [ ] $18\sqrt3$ m
- [ ] $12\sqrt3$ m
- [x] $6\sqrt3$ m

Petunjuk: Lebar sungai sisi depan, dan jarak jalan sisi samping.
Pembahasan: $18 \times \tan 30^\circ = 18 \times \frac13\sqrt3 = 6\sqrt3$. Jarak $12\sqrt3$ m adalah panjang garis pandangnya.
:::

:::cek
Puncak bukit terlihat dengan sudut elevasi 45° dari titik P dan 60° dari titik Q yang lebih dekat. Tinggi bukit itu 120 m. Jarak PQ adalah …

- [ ] $40\sqrt3$ m
- [ ] 120 m
- [x] $120 - 40\sqrt3$ m
- [ ] $120\sqrt3 - 120$ m

Petunjuk: Hitung jarak P dan jarak Q ke bukit, lalu kurangkan.
Pembahasan: Dari P jaraknya 120 m. Dari Q jaraknya $\frac{120}{\sqrt3} = 40\sqrt3$ m. Selisihnya $120 - 40\sqrt3$, kira-kira 50,7 m.
:::

:::cek
Dari jarak 10 m, dasar jendela terlihat dengan sudut elevasi 45° dan puncaknya 60°. Tinggi jendela itu sekitar …

- [ ] 2,7 m
- [x] 7,3 m
- [ ] 10 m
- [ ] 17,3 m

Petunjuk: $\sqrt3 \approx 1,73$.
Pembahasan: $10\sqrt3 - 10 \approx 17,3 - 10 = 7,3$ m. Angka 2,7 berasal dari $10 \times \tan 15^\circ$, yaitu saat sudutnya yang dikurangkan.
:::
