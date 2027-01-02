---
judul: Percepatan dan GLBB
soal: 9, 18
ringkas: Motor yang dipercepat menempuh jarak yang makin panjang setiap detiknya. Jalankan mobilnya dan lihat jejaknya.
pola: sains
sampul: gambar/lampu-hijau.webp
---
## Masalah | Lampu hijau menyala

![Motor dan mobil mulai melaju dari garis henti saat lampu lalu lintas menyala hijau](gambar/lampu-hijau.webp)

Motor yang tadinya diam melaju makin lama makin cepat. Dua motor bisa sama-sama mencapai 10 m/s, tetapi yang satu butuh 2 detik dan yang lain 5 detik.

:::tanya
Bagaimana mengukur seberapa cepat kecepatan itu bertambah?
:::

## Tebak dulu | Detik kedua

:::tebak detik-kedua
Sebuah mobil mulai dari diam dan dipercepat dengan tetap. Pada detik pertama ia maju 1 m. Berapa meter ia maju selama detik kedua saja?
- 1 m
- 2 m
- * 3 m
terbukti: Posisinya 1 m pada detik ke-1 dan 4 m pada detik ke-2, jadi selama detik kedua ia maju 3 m.
meleset: Posisinya 1 m pada detik ke-1 dan 4 m pada detik ke-2. Selama detik kedua saja ia maju 3 m. Coba di simulasi dengan kecepatan awal 0 dan percepatan 2 m/s².
:::

## Simulasi | Jejak mobil setiap detik

:::sim sim/gerak-mobil.html 640 Gerak lurus dan grafiknya
Perhatikan jarak antartitik jejaknya dan bentuk kedua grafiknya. Misi dinilai setelah mobilnya berjalan sampai detik ke-6.
misi: tetap | Gerak tetap: buat mobil menempuh 42 m dalam 6 s
misi: cepat | Gerak dipercepat: buat kecepatannya naik dari 2 m/s menjadi 14 m/s dalam 6 s
misi: berhenti | Gerak diperlambat: buat mobil berhenti tepat pada detik ke-4
:::

## Konsep dan contoh | Percepatan

:::svg gambar/percepatan.svg
latar: gambar/percepatan.webp
Kecepatan mobil ini bertambah 3 m/s setiap detik, jadi percepatannya 3 m/s².
:::

:::rumus Percepatan
Percepatan adalah perubahan kecepatan setiap satuan waktu.

$$a = \frac{v - v_0}{t}$$

| Lambang | Arti | Satuan |
|---|---|---|
| $a$ | percepatan | m/s² |
| $v_0$ | kecepatan awal | m/s |
| $v$ | kecepatan akhir | m/s |
| $t$ | selang waktu | s |
:::

:::definisi Gerak lurus berubah beraturan (GLBB)
Gerak lurus dengan percepatan tetap. Kalau kecepatannya bertambah, geraknya *dipercepat*. Kalau berkurang, geraknya *diperlambat* dan nilai $a$ negatif.
:::

Pada gerak dipercepat, grafik $s$-$t$ melengkung makin curam, sedangkan grafik $v$-$t$ berupa garis lurus miring.

:::contoh
Motor melaju 6 m/s, lalu dipercepat hingga 18 m/s dalam 4 s. Berapa percepatannya?

1. Perubahan kecepatan: $18 - 6 = 12$ m/s.
2. Bagi dengan waktunya: $a = \dfrac{12}{4} = 3$ m/s².

Jawaban: 3 m/s²
:::

### Jarak pada GLBB

Kecepatannya terus berubah, jadi pakai nilai tengah antara kecepatan awal dan kecepatan akhir:

$$s = \frac{v_0 + v}{2} \times t$$

Mobil pada gambar menempuh $\dfrac{2 + 14}{2} \times 4 = 32$ m dalam 4 s.

:::contoh
Mobil melaju 12 m/s, lalu direm hingga berhenti dalam 3 s. Tentukan percepatannya dan jarak yang ditempuh selama direm.

1. Kecepatan akhirnya 0, jadi $a = \dfrac{0 - 12}{3} = -4$ m/s². Tanda minus berarti diperlambat.
2. Jarak: $s = \dfrac{12 + 0}{2} \times 3 = 18$ m.

Jawaban: $-4$ m/s² dan 18 m.
:::

## Di dunia nyata | Kenapa harus menjaga jarak

:::nyata
### Jarak aman di jalan
ikon: spidometer
Rem tidak menghentikan motor seketika. Dengan rem yang sama, kecepatan dua kali lipat membuat waktu berhentinya dua kali lipat dan jarak berhentinya empat kali lipat.
:::

## Cek | Uji pemahamanmu

:::cek
Kereta mainan melaju 1 m/s. Tiga detik kemudian kecepatannya 7 m/s. Percepatannya adalah …

- [x] 2 m/s²
- [ ] 2,3 m/s²
- [ ] 2,7 m/s²
- [ ] 6 m/s²

Petunjuk: Hitung dulu perubahan kecepatannya.
Pembahasan: $a = \dfrac{7 - 1}{3} = 2$ m/s². Jawaban 2,3 muncul kalau kecepatan awalnya tidak dikurangkan, dan 6 muncul kalau lupa membagi dengan waktu.
:::

:::cek
Manakah ciri gerak lurus yang dipercepat beraturan?

- [ ] Grafik $s$-$t$ berupa garis lurus miring.
- [ ] Grafik $v$-$t$ berupa garis mendatar.
- [ ] Jarak yang ditempuh setiap detik selalu sama.
- [x] Kecepatan bertambah sama banyak setiap detik.

Petunjuk: Yang tetap pada GLBB adalah percepatannya.
Pembahasan: Percepatan tetap berarti kecepatan bertambah sama banyak setiap detik. Tiga pilihan lainnya adalah ciri GLB.
:::

:::cek
Bus melaju 12 m/s, lalu direm sampai berhenti dalam 4 s. Percepatannya adalah …

- [ ] 3 m/s²
- [x] –3 m/s²
- [ ] –8 m/s²
- [ ] –48 m/s²

Petunjuk: Kecepatan akhirnya nol. Kurangi kecepatan akhir dengan kecepatan awal.
Pembahasan: $a = \dfrac{0 - 12}{4} = -3$ m/s². Tanda negatif berarti kecepatannya berkurang.
:::
