---
judul: Dimensi
soal: 12, 16
ringkas: Tanpa menghitung apa pun, kamu bisa menemukan rumus yang pasti salah.
pola: sains
sampul: gambar/balok-mlt.webp
skrip: ukur
---
## Masalah | Rumus mana yang pasti salah?

![Balok kayu bertanda M dan L di atas papan, dengan dua balok T di bawahnya](gambar/balok-mlt.webp "Ilustrasi. Massa kali panjang, dibagi waktu dua kali.")

Kamu lupa rumus jarak untuk benda yang dipercepat dari keadaan diam. Di catatanmu ada dua coretan: $s = \frac12 at$ dan $s = \frac12 at^2$.

:::tanya
Bisakah yang salah ditemukan tanpa percobaan?
:::

## Tebak dulu | Periksa satuannya

:::tebak satuan-rumus
Percepatan $a$ bersatuan m/s² dan waktu $t$ bersatuan s. Satuan $at$ adalah …
- m
- * m/s
- m/s³
terbukti: Satu s mencoret satu s di penyebut. Hasilnya m/s, satuan kecepatan. Jadi $\frac12 at$ tidak mungkin sebuah jarak.
meleset: $\text{m/s}^2 \times \text{s} = \text{m/s}$. Itu satuan kecepatan, jadi $\frac12 at$ tidak mungkin sebuah jarak.
:::

## Simulasi | Susun dimensinya

Dimensi menunjukkan sebuah besaran tersusun dari besaran pokok apa saja. Massa ditulis $[\mathrm{M}]$, panjang $[\mathrm{L}]$, dan waktu $[\mathrm{T}]$.

:::alat dimensi Dari rumus ke dimensi
Kecepatan adalah jarak dibagi waktu, jadi dimensinya $[\mathrm{L}][\mathrm{T}]^{-1}$. Lanjutkan dari sana.
misi: percepatan | Susun dimensi percepatan
misi: gaya | Susun dimensi gaya
misi: daya | Susun dimensi daya
:::

## Konsep dan contoh | Tulis rumusnya, ganti dengan dimensi

| Besaran | Rumus | Satuan SI | Dimensi |
|---|---|---|---|
| Luas | panjang dikali lebar | m² | $[\mathrm{L}]^{2}$ |
| Massa jenis | massa : volume | kg/m³ | $[\mathrm{M}][\mathrm{L}]^{-3}$ |
| Kecepatan | jarak : waktu | m/s | $[\mathrm{L}][\mathrm{T}]^{-1}$ |
| Percepatan | kecepatan : waktu | m/s² | $[\mathrm{L}][\mathrm{T}]^{-2}$ |
| Gaya | massa dikali percepatan | kg·m/s² | $[\mathrm{M}][\mathrm{L}][\mathrm{T}]^{-2}$ |
| Usaha | gaya dikali jarak | $\text{kg}\cdot\text{m}^2/\text{s}^2$ | $[\mathrm{M}][\mathrm{L}]^{2}[\mathrm{T}]^{-2}$ |

:::contoh
Tentukan dimensi momentum, yaitu massa dikali kecepatan.

1. Dimensi massa $[\mathrm{M}]$, dan dimensi kecepatan $[\mathrm{L}][\mathrm{T}]^{-1}$.
2. Kalikan keduanya: $[\mathrm{M}][\mathrm{L}][\mathrm{T}]^{-1}$.

Jawaban: $[\mathrm{M}][\mathrm{L}][\mathrm{T}]^{-1}$
:::

Kalau penyebutnya punya pangkat, pangkatnya dikurangkan. Misalnya $[\mathrm{L}]$ dibagi $[\mathrm{L}]^{3}$ menjadi $[\mathrm{L}]^{-2}$.

### Mencari satuan sebuah konstanta

Dua ruas persamaan harus punya satuan yang sama. Jadi satuan yang belum diketahui bisa dicari.

:::contoh
Gaya pegas memenuhi $F = kx$, dengan $F$ gaya (N) dan $x$ pertambahan panjang (m). Apa satuan $k$ dalam satuan pokok SI?

1. Sendirikan konstantanya: $k = \dfrac{F}{x}$.
2. Tulis newton sebagai kg·m/s².
3. Bagi dengan m. Satu m tercoret, sisanya kg/s².

Jawaban: kg/s²
:::

:::awas Dimensi benar belum tentu rumusnya benar
Analisis dimensi tidak bisa memeriksa bilangan seperti $\frac12$. Rumus $s = at^2$ dimensinya cocok, padahal angka setengahnya hilang.
:::

## Cek | Uji pemahamanmu

:::cek
Energi kinetik dirumuskan $E = \frac12 mv^2$. Bentuk dimensinya adalah …

- [ ] $[\mathrm{M}][\mathrm{L}][\mathrm{T}]^{-1}$
- [ ] $[\mathrm{M}][\mathrm{L}][\mathrm{T}]^{-2}$
- [x] $[\mathrm{M}][\mathrm{L}]^{2}[\mathrm{T}]^{-2}$
- [ ] $[\mathrm{M}][\mathrm{L}]^{2}[\mathrm{T}]^{-3}$

Petunjuk: Kuadratkan dimensi kecepatan, lalu kalikan dengan $[\mathrm{M}]$.
Pembahasan: Kuadrat dari $[\mathrm{L}][\mathrm{T}]^{-1}$ adalah $[\mathrm{L}]^{2}[\mathrm{T}]^{-2}$. Dikali $[\mathrm{M}]$ menjadi $[\mathrm{M}][\mathrm{L}]^{2}[\mathrm{T}]^{-2}$, sama dengan dimensi usaha. Bilangan $\frac12$ tidak punya dimensi.
:::

:::cek
Hambatan pada bola kecil yang bergerak pelan di dalam minyak memenuhi $F = bv$, dengan $F$ gaya dan $v$ kecepatan. Satuan $b$ adalah …

- [ ] kg·m
- [x] kg/s
- [ ] kg/m
- [ ] kg·m/s

Petunjuk: $b = F : v$. Tulis newton dalam satuan pokok.
Pembahasan: kg·m/s² dibagi m/s sama dengan kg/s. Meternya tercoret, dan satu sekon juga tercoret.
:::

:::cek
Di antara rumus luas permukaan bola berikut, yang pasti salah menurut dimensinya adalah …

- [ ] $A = 4\pi r^2$
- [ ] $A = \pi r^2$
- [ ] $A = 2\pi r^2$
- [x] $A = 4\pi r^3$

Petunjuk: Luas berdimensi $[\mathrm{L}]^{2}$.
Pembahasan: $r^3$ berdimensi $[\mathrm{L}]^{3}$, yaitu volume. Rumus kedua dan ketiga juga keliru untuk bola, tetapi analisis dimensi tidak bisa menunjukkannya.
:::
