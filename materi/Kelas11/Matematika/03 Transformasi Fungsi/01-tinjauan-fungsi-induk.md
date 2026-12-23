---
judul: Enam Fungsi Dasar
soal: | 1 | 1
ringkas: Enam bentuk kawat ini cukup untuk menggambarkan lintasan bola, tarif ojek, sampai pertumbuhan bakteri. Kenali dulu bentuk asalnya.
pola: matematika
sampul: gambar/kawat.webp
skrip: transformasi
---

## Teka-teki | Kawat mana yang cocok?

![Enam kawat berwarna di atas kertas berkisi, masing-masing dibengkokkan menjadi bentuk yang berbeda](gambar/kawat.webp)

Bola basket yang dilempar bergerak melengkung: naik, lalu turun lagi.

:::tebak kawat
Kalau boleh dibalik dan digeser, kawat mana yang paling mirip dengan lintasan bola itu?
- Kawat biru yang lurus
- * Kawat merah yang seperti mangkuk
- Kawat hijau yang seperti huruf V
- Kawat ungu yang makin lama makin curam
terbukti: Lintasan bola adalah mangkuk yang dibalik. Di bab ini kamu akan belajar membalik, menggeser, dan menarik grafik seperti itu.
meleset: Lintasan bola melengkung halus di puncaknya, dan turunnya sama seperti naiknya. Di antara enam kawat, hanya yang merah begitu.
:::

## Cari polanya | Telusuri satu per satu

:::alat keluarga Enam grafik dasar
Pilih fungsinya, lalu geser $x$. Ada fungsi yang tidak selalu punya nilai.
misi: akar | Cari nilai $x$ yang membuat $\sqrt{x}$ tidak punya nilai
misi: nol | Cari nilai $x$ yang membuat $\frac1x$ tidak punya nilai
misi: kecil | Lihat nilai $2^x$ di $x = -4$. Apakah negatif?
:::

## Kenapa begitu | Bentuknya datang dari rumusnya

:::svg gambar/enam-grafik.svg
Garis hijau putus-putus adalah garis yang terus didekati grafiknya.
:::

Akar kuadrat hanya menerima bilangan yang tidak negatif, jadi grafiknya mulai dari $x = 0$. Pembagian dengan nol tidak punya hasil, jadi grafik $\frac1x$ terputus di sana. Nilai $2^x$ makin kecil ke kiri, tetapi tidak pernah nol.

## Rumus dan syaratnya | Nilai yang boleh dan yang muncul

:::definisi Empat istilah
**Fungsi dasar** atau fungsi induk adalah bentuk paling sederhana dari satu keluarga fungsi. **Daerah asal** berisi semua $x$ yang boleh dimasukkan. **Daerah hasil** berisi semua $y$ yang muncul. **Asimtot** adalah garis yang terus didekati grafik.
:::

| Fungsi dasar | Daerah asal | Daerah hasil |
|---|---|---|
| Linear, $x$ | semua bilangan real | semua bilangan real |
| Kuadrat, $x^2$ | semua bilangan real | $y \ge 0$ |
| Nilai mutlak, $\lvert x\rvert$ | semua bilangan real | $y \ge 0$ |
| Akar kuadrat, $\sqrt{x}$ | $x \ge 0$ | $y \ge 0$ |
| Eksponen, $2^x$ | semua bilangan real | $y > 0$ |
| Kebalikan, $\frac1x$ | $x \neq 0$ | $y \neq 0$ |

## Contoh bertahap | Pilih keluarganya

:::bertahap
### Bertambah sama banyak
Ongkos ojek Rp2.500 untuk setiap kilometer. Fungsi dasar mana yang cocok?
1. Setiap jarak bertambah 1 km, ongkosnya selalu bertambah Rp2.500.
2. Pertambahannya tetap, jadi grafiknya lurus.
3. Keluarganya linear: $y = 2.500x$.
### Luas ubin persegi
Panjang sisi ubin persegi adalah $x$ cm. Fungsi dasar mana yang cocok untuk luasnya?
1. Ubin bersisi 3 cm luasnya [[9]] cm².
2. Ubin bersisi 6 cm luasnya [[36]] cm², jadi sisi dua kali membuat luasnya [[4]] kali.
3. Rumusnya $y = x^2$, dari keluarga [[kuadrat]].
### Baca satu titik
Titik $(-5, n)$ terletak pada grafik $y = |x|$. Berapa nilai $n$?
jawab: 5
keliru: -5 | Nilai mutlak adalah jarak dari nol, jadi tidak pernah negatif.
bahas: $\lvert -5\rvert = 5$, jadi titiknya $(-5, 5)$.
:::

## Jebakan umum | Bentuk yang dikira ada

:::jebakan
### Akar dikira punya dua cabang
salah: Grafik $y = \sqrt{x}$ melewati $(9, 3)$ dan $(9, -3)$
benar: Grafik $y = \sqrt{x}$ hanya melewati $(9, 3)$
Tanda akar selalu berarti akar yang tidak negatif.
### Grafik eksponen dikira memotong sumbu x
salah: Jauh di kiri, grafik $2^x$ memotong sumbu $x$
benar: Grafik $2^x$ selalu di atas sumbu $x$
Nilai $2^{-10} = \frac{1}{1.024}$ sangat kecil, tetapi tetap positif.
:::

## Cek | Uji pemahamanmu

:::cek
Grafik yang tidak punya titik di sebelah kiri sumbu $y$ adalah …

- [ ] $y = x^2$
- [x] $y = \sqrt{x}$
- [ ] $y = 2^x$
- [ ] $y = \frac1x$

Petunjuk: Fungsi mana yang tidak menerima $x$ negatif?
Pembahasan: Akar bilangan negatif bukan bilangan real, jadi grafik $y = \sqrt{x}$ baru mulai di $x = 0$. Ketiga fungsi lain menerima $x$ negatif.
:::

:::cek
Daerah hasil fungsi $y = 5^x$ adalah …

- [ ] semua bilangan real
- [ ] $y \ge 0$
- [x] $y > 0$
- [ ] $x > 0$

Petunjuk: Bisakah $5^x$ bernilai nol?
Pembahasan: $5^x$ selalu positif dan tidak pernah nol. Pilihan $x > 0$ berbicara tentang daerah asal, bukan daerah hasil.
:::

:::cek
Jarak dua kota 240 km. Waktu tempuhnya $t = \frac{240}{v}$ jam untuk kelajuan $v$ km/jam. Fungsi dasarnya adalah …

- [ ] linear
- [ ] kuadrat
- [ ] eksponen
- [x] kebalikan

Petunjuk: Lihat letak $v$ di rumusnya.
Pembahasan: Variabelnya menjadi penyebut, sama seperti $\frac1x$. Kelajuan dua kali membuat waktunya tinggal separuh.
:::
