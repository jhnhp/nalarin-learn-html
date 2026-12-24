---
judul: Vektor Sama, Negatif, dan Kelipatannya
soal: 2, 4 | 2 | 2
ringkas: Satu perintah menggeser seluruh pertunjukan drone. Tanda minus dan angka di depan vektor mengubah perintah itu.
pola: sains
sampul: gambar/drone-malam.webp
skrip: vektor
---

## Masalah | Satu perintah untuk semua drone

![Puluhan drone bercahaya membentuk anak panah di langit malam, ditonton orang-orang di tepi danau kota](gambar/drone-malam.webp)

Drone-drone ini harus bergeser tanpa merusak bentuk anak panahnya. Komputer mengirim **satu perintah** yang sama ke semuanya.

:::tanya
Apa saja yang harus disebut di perintah itu?
:::

## Tebak dulu | Perintah pulang

:::tebak pulang
Semua drone bergeser 10 m dengan arah 37°. Perintah mana yang mengembalikannya ke tempat semula?
- 10 m dengan arah 143°
- * 10 m dengan arah 217°
- 10 m dengan arah 323°
terbukti: Arah sebaliknya selalu berselisih 180°, dan $37^\circ + 180^\circ = 217^\circ$.
meleset: Yang benar 217°. Arah sebaliknya selalu berselisih 180°, dan $37^\circ + 180^\circ = 217^\circ$.
:::

## Simulasi | Perintah dikali k

:::alat formasi Kirim perintah k × A
Panah biru adalah perintah $\vec{A}$, yaitu 10 m dengan arah 37°. Lima drone menjalankan $k\vec{A}$.
misi: balik | Geser formasi 10 m ke arah sebaliknya
misi: jauh | Geser formasi 15 m dengan arah 217°
misi: nol | Buat formasi tidak bergeser
:::

## Konsep dan contoh | Panjang dan arah

Kelima panah jingga tadi pangkalnya berbeda, tetapi vektornya **sama**, karena panjang dan arahnya sama.

:::alat kembar Temukan kembarannya
Ketuk panah yang cocok. Tempatnya boleh di mana saja.
misi: sama | Temukan semua yang sama dengan A
misi: lawan | Temukan semua yang sama dengan −A
misi: dua | Temukan semua yang sama dengan 2A
:::

:::rumus Kelipatan vektor
$$|k\vec{A}| = |k| \times |\vec{A}|$$

Kalau $k$ positif, arahnya tetap. Kalau $k$ negatif, arahnya berbalik 180°.
:::

:::svg gambar/kelipatan.svg
Angka di depan mengubah panjang. Tanda minus membalik arah.
:::

:::bertahap
### Arah di atas 180°
Vektor $\vec{A}$ besarnya 6 N dengan arah 250°. Tentukan $-1,5\vec{A}$.
1. Besarnya $1,5 \times 6 = 9$ N.
2. Tandanya minus, jadi arahnya berbalik.
3. $250^\circ + 180^\circ = 430^\circ$ melewati satu putaran, jadi pakai $250^\circ - 180^\circ = 70^\circ$.
4. Hasilnya 9 N dengan arah 70°.
### Kecepatan dikali waktu
Drone terbang $\vec{v} = 3$ m/s dengan arah 20° selama 4 s. Perpindahannya $4\vec{v}$.
1. Besarnya $4 \times 3 =$ [[12]] m.
2. Waktu selalu positif, jadi arahnya tetap [[20]]°.
3. Untuk pulang, arahnya $20^\circ + 180^\circ =$ [[200]]°.
### Coba sendiri
Vektor $\vec{P}$ berarah 40°, dan $\vec{Q} = -3\vec{P}$. Berapa derajat arah $\vec{Q}$?
jawab: 220
satuan: °
keliru: 120 | Angka 3 mengalikan panjangnya, bukan sudutnya.
keliru: 40 | Tandanya minus, jadi arahnya berbalik.
bahas: Arahnya berbalik: $40^\circ + 180^\circ = 220^\circ$. Panjangnya tiga kali $\vec{P}$.
:::

## Di dunia nyata | Vektor yang dikalikan

:::nyata
### 22.580 drone
ikon: chip
Februari 2026, [satu komputer](https://www.guinnessworldrecords.com/world-records/657119-most-multirotor-drones-airborne-simultaneously-from-a-single-computer%C2%A0outdoors) di Hefei, Tiongkok, mengendalikan 22.580 drone sekaligus.
### Gaya dan percepatan
ikon: dorong
Di rumus $\vec{F} = m\vec{a}$, massa selalu positif. Jadi gaya total dan percepatan selalu searah.
:::

## Cek | Uji pemahamanmu

:::cek
Dua vektor disebut sama kalau …

- [ ] pangkalnya di titik yang sama
- [ ] besarnya sama, arahnya boleh berbeda
- [ ] arahnya sama, besarnya boleh berbeda
- [x] besar dan arahnya sama

Petunjuk: Ingat kelima panah jingga di pertunjukan drone.
Pembahasan: Yang menentukan hanya besar dan arahnya. Letak pangkalnya tidak berpengaruh.
:::

:::cek
Percepatan sebuah benda $\vec{a} = 4$ m/s² dengan arah 200°. Vektor $-\frac{1}{2}\vec{a}$ adalah …

- [x] 2 m/s² dengan arah 20°
- [ ] 2 m/s² dengan arah 200°
- [ ] −2 m/s² dengan arah 20°
- [ ] 8 m/s² dengan arah 20°

Petunjuk: Hitung besarnya dulu, baru balik arahnya.
Pembahasan: Besarnya $\frac{1}{2} \times 4 = 2$ m/s², dan arahnya $200^\circ - 180^\circ = 20^\circ$. Besar vektor tidak pernah negatif.
:::

:::cek
Diketahui $\vec{C} = -5\vec{D}$. Pernyataan yang benar adalah …

- [ ] $\vec{C}$ lebih pendek daripada $\vec{D}$
- [ ] arah $\vec{C}$ dan $\vec{D}$ sama
- [x] $\vec{C}$ lima kali panjang $\vec{D}$ dan berlawanan arah
- [ ] besar $\vec{C}$ bernilai negatif

Petunjuk: Pisahkan arti angka 5 dan arti tanda minusnya.
Pembahasan: Angka 5 membuatnya lima kali lebih panjang. Tanda minus membalik arahnya.
:::
