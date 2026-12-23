---
judul: Merangkai Fungsi Sehari-hari
soal: 19, 20 | 17, 18 | 17, 18, 19, 20
ringkas: Dari menit ke baterai, dari baterai ke jarak. Rantainya bisa dijalankan maju dan mundur.
pola: matematika
sampul: gambar/isi-daya.webp
skrip: komposisi
---

## Teka-teki | Sepuluh menit mengisi daya

![Mobil biru tersambung kabel ke alat pengisi daya yang layarnya menunjukkan 20%](gambar/isi-daya.webp)

Baterai mobil listrik ini terisi 20%. Setiap menit bertambah 1,5%, dan setiap 1% cukup untuk 4 km.

:::tebak sepuluh-menit
Setelah diisi 10 menit, sejauh apa mobil itu bisa berjalan?
- 60 km
- 80 km
- * 140 km
terbukti: Baterainya menjadi 20 + 15, yaitu 35%. Jaraknya $35 \times 4 = 140$ km.
meleset: Isi awalnya ikut dipakai. Baterainya menjadi 20 + 15, yaitu 35%, dan jaraknya $35 \times 4 = 140$ km.
:::

## Cari polanya | Maju, lalu mundur

:::alat isi-daya Dari menit ke kilometer
Geser lama mengisinya. Setelah itu tukar arahnya: tentukan jaraknya, lalu baca menitnya.
misi: maju | Isi sampai mobilnya bisa menempuh 200 km
misi: penuh | Isi sampai baterainya 80%
misi: mundur | Tentukan jarak 260 km, lalu baca lama mengisinya
:::

## Kenapa begitu | Dua rumus menjadi satu

Baterainya $P(t) = 20 + 1,5t$ persen, dan jaraknya $J(P) = 4P$ km. Masukkan yang pertama ke yang kedua:

$$J(P(t)) = 4(20 + 1,5t)$$

$$J(P(t)) = 80 + 6t$$

Artinya, 80 km sudah tersedia sebelum diisi, dan setiap menit menambah 6 km.

Untuk mundur, balik satu per satu dari ujung: jarak dibagi 4, dikurangi 20, lalu dibagi 1,5.

## Rumus dan syaratnya | Merangkai dan membalik

:::rumus Model berantai
$$y = f(g(x))$$
$$x = g^{-1}(f^{-1}(y))$$

Satuan keluaran $g$ harus sama dengan satuan masukan $f$.
:::

Domainnya mengikuti keadaan. Model mobil ini hanya dipakai sampai baterainya 80%, jadi $0 \leq t \leq 40$.

:::info Catatan buku
Halaman 127 nomor 10 memakai $h = \frac{1}{2}gt^2$ untuk lama di udara. Waktu $t$ di rumus itu hanya waktu turunnya. Lama di udara $T$ dua kalinya, jadi

$$h = \frac{1}{8}gT^2$$
:::

## Contoh bertahap | Termometer pendaki

:::bertahap
### Dari ketinggian ke Fahrenheit
Suhu di kaki gunung 27 °C dan turun 6 °C setiap naik 1 km: $C(h) = 27 - 6h$. Termometernya memakai $F(C) = 1,8C + 32$. Tulis suhunya sebagai fungsi ketinggian.
1. Masukkan $C(h)$ ke $F$: $1,8(27 - 6h) + 32$.
2. Buka kurungnya: $48,6 - 10,8h + 32$.
3. Jadi $F(C(h)) = 80,6 - 10,8h$.
### Dari Fahrenheit ke ketinggian
Termometer itu menunjukkan 59 °F. Berapa ketinggian pendakinya?
1. Balik $F$ dulu: $59 - 32 = 27$, lalu dibagi 1,8 menjadi [[15]] °C.
2. Suhunya sudah turun $27 - 15 =$ [[12]] °C.
3. Dibagi 6, ketinggiannya [[2]] km.
### Mengisi bak
Bak berisi $V(t) = 40 + 12t$ liter setelah $t$ menit. Tinggi airnya $h(V) = \frac{V}{20}$ cm. Berapa menit sampai airnya setinggi 17 cm?
jawab: 25
satuan: menit
keliru: 340 | Itu isi baknya dalam liter. Masih ada satu langkah mundur lagi.
keliru: 300 | Itu tambahan airnya dalam liter. Bagi lagi dengan 12.
bahas: $V = 20 \times 17 = 340$ liter. Tambahannya $340 - 40 = 300$ liter, jadi $t = 300 : 12 = 25$ menit.
:::

## Jebakan umum | Rantai yang terputus

:::jebakan
### Satu mesin terlewat
salah: Jaraknya langsung 4 kali lama mengisi
benar: Menit diubah menjadi persen baterai dulu
Angka 4 dipakai per 1% baterai, bukan per menit.
### Mundur dengan urutan maju
salah: Dari 260 km, dikurangi 20 dulu, lalu dibagi 1,5
benar: Dibagi 4 dulu, dikurangi 20, lalu dibagi 1,5
Angka 20 satuannya persen, jadi tidak bisa dikurangkan dari kilometer.
:::

## Cek | Uji pemahamanmu

:::cek
Satu kaus memerlukan 1,5 m kain, dan harga kain Rp30.000 per meter. Biaya kain untuk $n$ kaus adalah …

- [ ] $20.000n$ rupiah
- [x] $45.000n$ rupiah
- [ ] $30.000n + 1,5$ rupiah
- [ ] $31.500n$ rupiah

Petunjuk: Ubah banyak kaus menjadi meter kain dulu.
Pembahasan: Kainnya $1,5n$ meter, jadi biayanya $30.000 \times 1,5n = 45.000n$ rupiah.
:::

:::cek
Dari model mobil tadi, $J(P(t)) = 80 + 6t$. Apa arti angka 80?

- [ ] Batas pengisian baterainya, dalam persen
- [ ] Lama mengisi baterainya, dalam menit
- [ ] Tambahan jarak setiap menit
- [x] Jarak yang bisa ditempuh sebelum diisi, dalam km

Petunjuk: Masukkan $t = 0$.
Pembahasan: Saat $t = 0$, baterainya 20% dan jaraknya $4 \times 20 = 80$ km.
:::

:::cek
Air dipanaskan. Suhunya $C(t) = 25 + 3t$ °C setelah $t$ menit, dan suhu Kelvinnya $K(C) = C + 273$. Kapan suhunya 343 K?

- [x] Setelah 15 menit
- [ ] Setelah 23 menit
- [ ] Setelah 45 menit
- [ ] Setelah 106 menit

Petunjuk: Mundur dua langkah: ubah ke Celsius dulu.
Pembahasan: $343 - 273 = 70$ °C. Lalu $3t = 70 - 25 = 45$, jadi $t = 15$ menit.
:::
