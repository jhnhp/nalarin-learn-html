---
judul: Gerak Lurus Beraturan dan Grafiknya
soal: 9 | 3
ringkas: Dua kereta dari arah berlawanan harus bertemu tepat di stasiun. Jadwalnya dibaca dari perpotongan dua garis lurus.
pola: sains
sampul: gambar/silang-kereta.webp
skrip: kinematika
---

## Masalah | Satu rel untuk dua arah

![Dua kereta berpapasan di stasiun kecil. Di luar stasiun, kedua relnya menyatu menjadi satu](gambar/silang-kereta.webp)

Di luar stasiun relnya hanya satu. Jadi, dua kereta dari arah berlawanan harus bertemu tepat di stasiun.

:::tebak jam-berangkat
Kereta merah tiba di stasiun pukul 08.18. Kereta kuning datang dari kota yang jaraknya 12 km dari stasiun, dengan kelajuan 60 km/jam. Kapan kereta kuning harus berangkat?
- 08.00
- * 08.06
- 08.12
terbukti: 60 km/jam berarti 1 km setiap menit, jadi 12 km perlu 12 menit.
meleset: Kelajuannya 1 km setiap menit, jadi perjalanannya 12 menit. Kereta kuning berangkat pukul 08.06.
:::

## Simulasi | Susun jadwalnya

:::alat gapeka Jalur 30 km dengan satu stasiun
Kereta merah dan kuning berangkat dari ujung yang berlawanan. Garis di grafik menunjukkan letaknya setiap saat.
misi: silang | Kereta kuning melaju 60 km/jam. Atur waktu berangkatnya supaya keduanya bertemu di stasiun
misi: cepat | Lakukan lagi dengan kereta kuning 90 km/jam
misi: telat | Kereta kuning baru bisa berangkat di menit ke‑9. Atur kelajuannya
:::

## Konsep dan contoh | Kecepatan tetap, garis lurus

Benda yang kecepatannya tetap (konstan) menempuh jarak yang sama di setiap detik. Geraknya disebut **gerak lurus beraturan** (GLB).

:::rumus GLB
$$x = x_0 + vt$$
- $x_0$: posisi awal (m), $v$: kecepatan (m/s)
:::

:::svg gambar/grafik-glb.svg
Makin curam garisnya, makin cepat geraknya. Garis yang turun berarti bergerak mundur.
:::

Di titik potong dua garis, kedua benda berada di tempat yang sama pada waktu yang sama. Cara mencarinya: samakan kedua posisinya.

:::bertahap
### Membaca grafik sepeda
Grafik posisi sebuah sepeda berupa garis lurus dari 50 m saat $t = 0$ ke 250 m saat $t = 40$ s. Apa persamaannya?
1. Kemiringannya $\frac{250 - 50}{40} = 5$ m/s.
2. Garisnya mulai dari 50 m, jadi $x = 50 + 5t$.
### Kapan bertemu?
Dua pelari di jalan lurus berlari saling mendekat. Posisinya $x_A = 4t$ dan $x_B = 90 - 5t$.
1. Posisinya sama saat $4t = 90 - 5t$, atau $9t = 90$, jadi $t =$ [[10]] s.
2. Keduanya bertemu di $x =$ [[40]] m.
### Garis di jadwal kereta
Di grafik jadwal, garis sebuah kereta turun lurus dari km 45 di menit ke‑10 sampai km 15 di menit ke‑30. Berapa kelajuannya?
jawab: 90
satuan: km/jam
keliru: 1,5 | Itu dalam km per menit. Ubah menjadi km/jam.
keliru: 60 | Pakai selang waktunya, bukan waktu tibanya.
bahas: Kereta menempuh $45 - 15 = 30$ km dalam 20 menit, yaitu 1,5 km per menit atau $1,5 \times 60 = 90$ km/jam.
:::

:::info Catatan buku
Halaman 45 menulis bahwa GLB tidak punya kecepatan sesaat. Sebenarnya ada, dan nilainya selalu sama dengan kecepatan rata-ratanya. Di halaman 47, kecepatan juga ditulis sama dengan $\tan\alpha$. Itu hanya benar kalau tinggi dan lebarnya dibaca dari angka di sumbu, bukan dari sudut di kertas.
:::

## Di dunia nyata | Kecepatan tetap yang berguna

:::nyata
### Jadwal kereta sungguhan
ikon: jam
Petugas kereta api memakai [Gapeka](https://paralegal.id/pengertian/grafik-perjalanan-kereta-api/), grafik perjalanan kereta. Di sana terlihat di mana kereta-kereta berpapasan dan saling menyusul.
### Seberapa jauh petirnya?
ikon: petir
Kilat terlihat seketika, sedangkan bunyinya berjalan kira-kira [1 km setiap 3 detik](https://www.noaa.gov/jetstream/learning-lesson-determining-distance-to-thunderstorm). Kalau gunturnya terdengar 9 detik kemudian, petirnya berjarak sekitar 3 km.
:::

## Cek | Uji pemahamanmu

:::cek
Garis posisi dua mobil di grafik yang sama ternyata sejajar. Artinya, kedua mobil …

- [x] kecepatannya sama dan tidak pernah bertemu
- [ ] berangkat dari tempat yang sama
- [ ] bertemu satu kali
- [ ] diam di tempat yang berbeda

Petunjuk: Apa arti kemiringan di grafik ini?
Pembahasan: Garis sejajar punya kemiringan yang sama, jadi kecepatannya sama. Jarak antara keduanya tetap, sehingga tidak pernah bertemu.
:::

:::cek
Posisi sebuah kapal di sungai $x = 120 - 8t$, dengan $x$ dalam meter dan $t$ dalam sekon. Kapal itu berada di $x = 40$ m saat …

- [ ] $t = 5$ s
- [ ] $t = 15$ s
- [ ] $t = 20$ s
- [x] $t = 10$ s

Petunjuk: Berapa meter kapal itu harus bergerak dari 120 m ke 40 m?
Pembahasan: $120 - 40 = 80$ m ditempuh dengan kelajuan 8 m/s, jadi waktunya $\frac{80}{8} = 10$ s.
:::

:::cek
Grafik posisi sebuah lift barang naik lurus dari 0 ke 12 m dalam 6 s, mendatar selama 5 s, lalu turun lurus ke 0 dalam 4 s. Kecepatannya saat turun adalah …

- [ ] $-2$ m/s
- [x] $-3$ m/s
- [ ] $3$ m/s
- [ ] $-0,8$ m/s

Petunjuk: Pakai hanya bagian garis yang turun.
Pembahasan: Saat turun, posisinya berubah dari 12 m ke 0 dalam 4 s, jadi $\frac{0 - 12}{4} = -3$ m/s. Tanda minus berarti ke bawah.
:::
