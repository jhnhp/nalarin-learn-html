---
judul: Mekanisme Reaksi
ringkas: Banyak reaksi berlangsung dalam beberapa tahap, dan tahap yang paling lambat menentukan lajunya.
pola: sains
sampul: gambar/dapur-roti.webp
skrip: kinetika
---

## Masalah | Adonan yang antre

![Dapur roti. Mikser mengaduk 30 adonan per jam, dua loyang adonan antre, satu oven memanggang 20 roti per jam, dan meja bungkus sanggup membungkus 40 roti per jam](gambar/dapur-roti.webp)

Dapur ini ingin menghasilkan lebih banyak roti. Uangnya hanya cukup untuk menambah satu alat.

:::tanya
Alat mana yang sebaiknya ditambah?
:::

## Tebak dulu | Mikser kedua

:::tebak mikser
Miksernya ditambah satu, jadi ada 60 adonan per jam. Roti yang jadi tiap jam …
- menjadi 60
- menjadi 40
- * tetap 20
terbukti: Ovennya tetap 20 per jam, jadi adonannya hanya menumpuk. Coba sendiri di bawah.
meleset: Roti yang jadi tetap 20, karena ovennya tidak bertambah cepat. Coba sendiri di bawah.
:::

## Simulasi | Satu jam di dapur roti

:::alat antre Tiga tahap membuat roti
Bingkai ungu menandai tahap yang paling lambat.
misi: aduk | Percepat mikser saja
misi: empat | Hasilkan 40 roti dalam satu jam
misi: lain | Jadikan mikser yang paling lambat
:::

## Konsep dan contoh | Reaksi juga punya tahap

:::definisi Mekanisme reaksi
Urutan tahap dari pereaksi sampai produk. Tahap yang paling lambat disebut **tahap penentu laju**.
:::

Contohnya reaksi berikut. Di bawah 225 °C, reaksinya berlangsung [dalam dua tahap](https://openstax.org/books/chemistry-2e/pages/12-6-reaction-mechanisms).

$$\mathrm{NO_2 + CO \rightarrow NO + CO_2}$$

:::alat estafet Satu atom O dioper dua kali
Tahap 2 diperlambat supaya terlihat.
misi: jadi | Jalankan kedua tahapnya
misi: co | Jadikan CO 3 kali, lalu jalankan
misi: no2 | Buat lajunya 9 kali semula
:::

:::svg gambar/jumlah-tahap.svg
$\mathrm{NO_3}$ terbentuk di tahap 1, lalu habis di tahap 2. Zat seperti ini disebut **zat antara**, dan tidak muncul di reaksi total.
:::

:::rumus Persamaan laju dari tahap lambat
$$r = k[\mathrm{NO_2}]^2$$
Tahap lambatnya mempertemukan dua molekul $\mathrm{NO_2}$, jadi pangkatnya 2. CO tidak ikut, karena baru dipakai di tahap cepat.
:::

:::svg gambar/dua-bukit.svg
Setiap tahap punya bukit energinya sendiri. Bukit tahap 1 jauh lebih tinggi, jadi tahap 1 paling lambat.
:::

:::bertahap
### Persamaan laju dari dua tahap
Reaksi $\mathrm{2NO_2 + F_2 \rightarrow 2NO_2F}$ punya dua tahap. Apa persamaan lajunya?

| Tahap | Reaksi |
|---|---|
| 1, lambat | $\mathrm{NO_2 + F_2 \rightarrow NO_2F + F}$ |
| 2, cepat | $\mathrm{NO_2 + F \rightarrow NO_2F}$ |

1. F terbentuk di tahap 1 dan habis di tahap 2, jadi F zat antara.
2. Tahap lambat memakai satu $\mathrm{NO_2}$ dan satu $\mathrm{F_2}$.
3. Jadi $r = k[\mathrm{NO_2}][\mathrm{F_2}]$. Koefisien 2 di reaksi total tidak menjadi pangkat.
### Iodida di busa raksasa
Di Pelajaran 9, iodida mempercepat penguraian $\mathrm{H_2O_2}$. Apa peran iodida di kedua tahap ini?

| Tahap | Reaksi |
|---|---|
| 1, lambat | $\mathrm{H_2O_2 + I^- \rightarrow H_2O + IO^-}$ |
| 2, cepat | $\mathrm{H_2O_2 + IO^- \rightarrow H_2O + O_2 + I^-}$ |

1. Setelah dijumlahkan, $\mathrm{H_2O_2}$ yang terpakai ada [[2]] molekul.
2. Orde terhadap $\mathrm{H_2O_2}$, dari tahap lambat, adalah [[1]].
3. $\mathrm{I^-}$ dipakai di tahap 1 dan terbentuk lagi di tahap 2, jadi perannya sebagai [[katalis|katalisator]].
### Menghitung lajunya
Reaksi $2\mathrm{A} + \mathrm{B} \rightarrow \mathrm{C}$ punya tahap lambat $\mathrm{A} + \mathrm{B} \rightarrow \mathrm{D}$. Konsentrasi A dijadikan 5 kali dan B dijadikan 2 kali. Lajunya menjadi berapa kali semula?
jawab: 10
satuan: kali
keliru: 50 | Pangkatnya dari tahap lambat, bukan dari koefisien reaksi total.
keliru: 7 | Pengaruhnya dikalikan, bukan dijumlahkan.
keliru: 20 | Pangkat B juga 1, karena tahap lambat hanya memakai satu B.
keliru: 5 | B juga ikut di tahap lambat.
bahas: Tahap lambat memakai satu A dan satu B, jadi $r = k[\mathrm{A}][\mathrm{B}]$. Lajunya $5 \times 2 = 10$ kali semula.
:::

:::jebakan
### Zat antara dikira katalis
salah: Zat antara sama dengan katalis, karena keduanya tidak ada di reaksi total.
benar: Katalis **dipakai dulu**, lalu terbentuk lagi. Zat antara **terbentuk dulu**, lalu habis.
Di busa raksasa, $\mathrm{I^-}$ katalis dan $\mathrm{IO^-}$ zat antara.
:::

:::info Di atas 225 °C
Di suhu ini CO langsung menabrak $\mathrm{NO_2}$, seperti di [Pelajaran 1](#teori-tumbukan-dan-energi-aktivasi). Tahapnya hanya satu, jadi $r = k[\mathrm{NO_2}][\mathrm{CO}]$.
:::

## Di dunia nyata | Mencari tahap yang lambat

:::nyata
### Pupuk dari udara
ikon: tunas
Bahan dasar pupuk adalah amonia, yang dibuat dari nitrogen dan hidrogen. Tahap yang paling lambat adalah [putusnya ikatan nitrogen](https://nobelprize.org/prizes/chemistry/2007/popular-information). Kalau ingin lebih cepat, tahap itulah yang harus dipercepat.
### Satu klorin, 100.000 ozon
ikon: awan-matahari
Atom Cl mengambil satu O dari ozon dan menjadi ClO. ClO lalu [bertemu atom O](https://csl.noaa.gov/assessments/ozone/2022/downloads/twentyquestions/Q8.pdf), dan Cl lepas lagi. Satu atom klorin bisa merusak [lebih dari 100.000 molekul ozon](https://19january2021snapshot.epa.gov/ozone-layer-protection/basic-ozone-layer-science_.html).
:::

## Cek | Uji pemahamanmu

:::cek
Tempat cuci mobil bisa menyabuni 12 mobil per jam, membilas 15, dan mengeringkan 6. Supaya lebih banyak mobil selesai, yang perlu ditambah adalah alat untuk …

- [ ] menyabuni
- [ ] membilas
- [ ] menyabuni dan membilas
- [x] mengeringkan

Petunjuk: Di tahap mana mobilnya antre?
Pembahasan: Hanya 6 mobil per jam yang bisa dikeringkan. Itu tahap paling lambat, jadi itu yang menentukan hasilnya.
:::

:::cek
Suatu reaksi punya dua tahap berikut. Zat antaranya adalah …

| Tahap | Reaksi |
|---|---|
| 1, lambat | $\mathrm{X_2} + \mathrm{Y} \rightarrow \mathrm{XY} + \mathrm{X}$ |
| 2, cepat | $\mathrm{X} + \mathrm{Y} \rightarrow \mathrm{XY}$ |

- [x] $\mathrm{X}$
- [ ] $\mathrm{Y}$
- [ ] $\mathrm{X_2}$
- [ ] $\mathrm{XY}$

Petunjuk: Cari zat yang terbentuk, lalu habis.
Pembahasan: $\mathrm{X}$ terbentuk di tahap 1 dan habis di tahap 2. $\mathrm{XY}$ juga terbentuk, tetapi tidak dipakai lagi, jadi produk.
:::

:::cek
Reaksi $\mathrm{4HBr} + \mathrm{O_2} \rightarrow \mathrm{2H_2O} + \mathrm{2Br_2}$ dimulai dengan tahap lambat $\mathrm{HBr} + \mathrm{O_2} \rightarrow \mathrm{HOOBr}$. Persamaan lajunya …

- [ ] $r = k[\mathrm{HBr}]^4[\mathrm{O_2}]$
- [ ] $r = k[\mathrm{H_2O}]^2[\mathrm{Br_2}]^2$
- [ ] $r = k[\mathrm{HBr}]^4$
- [x] $r = k[\mathrm{HBr}][\mathrm{O_2}]$

Petunjuk: Ada berapa HBr di tahap lambat?
Pembahasan: Tahap lambat memakai satu HBr dan satu $\mathrm{O_2}$, jadi pangkatnya masing-masing 1. Koefisien 4 di reaksi total tidak dipakai.
:::
