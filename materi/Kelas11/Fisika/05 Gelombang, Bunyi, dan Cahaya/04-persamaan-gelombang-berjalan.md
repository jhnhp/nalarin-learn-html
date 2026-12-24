---
judul: Persamaan Gelombang Berjalan
soal: 9 | 2 | 7
ringkas: Rumus yang tahu tinggi air di mana saja dan kapan saja.
pola: sains
sampul: gambar/animasi.webp
skrip: gelombang
---

## Masalah | Laut buatan komputer

![Layar komputer menampilkan permukaan laut berupa jaring garis, dengan lampu meja dan papan gambar digital di depannya](gambar/animasi.webp)

Laut di film Titanic [dibuat dengan komputer](https://arxiv.org/pdf/1109.6494). Banyak gelombang dijumlahkan, lalu dihitung lagi untuk setiap gambar.

:::tanya
Rumus apa yang bisa memberi tahu tinggi air di mana saja, kapan saja?
:::

## Tebak dulu | Satu tanda diganti

:::tebak tanda
Rumus $y = A\sin(\omega t - kx)$ menggambarkan gelombang yang merambat ke kanan. Kalau tanda minusnya diganti plus, gelombangnya …
- menjadi lebih tinggi
- berhenti
- * berbalik ke kiri
terbukti: Tanda di depan $kx$ menentukan arah rambatnya. Coba ganti di alat berikut.
meleset: Gelombangnya berbalik ke kiri. Coba ganti tandanya di alat berikut.
:::

## Simulasi | Rakit gelombangmu

:::alat rakit Rumus dan gelombangnya
Titik jingga adalah sumber gelombangnya, di $x = 0$.
misi: panjang | Buat panjang gelombangnya 2 m
misi: kiri | Buat gelombang setinggi mungkin yang merambat ke kiri
misi: laju | Buat gelombang yang melaju 1,5 m/s ke kanan
:::

## Konsep dan contoh | Arti setiap bagian

:::svg gambar/bedah-rumus.svg
$y$ adalah simpangan di tempat yang berjarak $x$ dari sumber, pada saat $t$.
:::

:::rumus Persamaan gelombang berjalan
$$y = A\sin(\omega t - kx)$$
$$v = \dfrac{\omega}{k}$$
Bentuk lain yang sama artinya:
$$y = A\sin 2\pi\left(\dfrac{t}{T} - \dfrac{x}{\lambda}\right)$$
$\omega$ **kecepatan sudut** atau frekuensi sudut (rad/s), dan $k$ **bilangan gelombang** (rad/m).
:::

| Tanda | Artinya |
|---|---|
| $-kx$ | merambat ke kanan |
| $+kx$ | merambat ke kiri |
| $A$ positif | sumbernya mulai bergerak ke atas |
| $A$ negatif | sumbernya mulai bergerak ke bawah |

:::contoh Membaca satu rumus
Gelombang di tali memenuhi $y = 0,03\sin(12\pi t - 4\pi x)$, dalam meter dan sekon. Apa saja yang bisa dibaca?

1. $A = 0,03$ m
2. $\omega = 12\pi = 2\pi f$, jadi $f = 6$ Hz
3. $k = 4\pi = \dfrac{2\pi}{\lambda}$, jadi $\lambda = 0,5$ m
4. $v = \dfrac{12\pi}{4\pi} = 3$ m/s, ke kanan karena tandanya minus

Jawaban: amplitudo 0,03 m, frekuensi 6 Hz, panjang gelombang 0,5 m, laju 3 m/s ke kanan
:::

:::bertahap
### Simpangan di satu tempat
Gelombang $y = 0,05\sin(4\pi t - \pi x)$. Berapa simpangan titik di $x = 1,5$ m pada saat $t = 0,5$ s?
1. $4\pi t - \pi x = 2\pi - 1,5\pi = 0,5\pi$
2. $\sin(0,5\pi) = 1$
3. $y = 0,05 \times 1 = 0,05$ m, tepat di puncak.
### Gelombang ke kiri
Baca rumus $y = 0,08\sin(5\pi t + 2\pi x)$.
1. $2\pi f = 5\pi$, jadi $f =$ [[2,5]] Hz
2. $\dfrac{2\pi}{\lambda} = 2\pi$, jadi $\lambda =$ [[1]] m
3. $v = \lambda f =$ [[2,5]] m/s ke kiri
### Menulis rumusnya
Gelombang ke kanan beramplitudo 5 cm, periodenya 0,25 s, dan panjang gelombangnya 40 cm. Rumusnya $y = 0,05\sin(8\pi t - n\pi x)$. Berapa $n$?
jawab: 5
keliru: 0,8 | $k$ adalah $2\pi$ dibagi $\lambda$, bukan dikali.
keliru: 0,05 | Ubah dulu 40 cm menjadi meter.
bahas: $k = \dfrac{2\pi}{0,4} = 5\pi$, jadi $n = 5$.
:::

## Cek | Uji pemahamanmu

:::cek
Gelombang $y = 0,04\sin(6\pi t + 2\pi x)$ dalam meter dan sekon merambat …

- [ ] ke kanan dengan laju 3 m/s
- [ ] ke kanan dengan laju 12 m/s
- [x] ke kiri dengan laju 3 m/s
- [ ] ke kiri dengan laju 12 m/s

Petunjuk: Lihat tanda di depan $2\pi x$, lalu bagi $\omega$ dengan $k$.
Pembahasan: Tandanya plus, jadi ke kiri. Lajunya $\dfrac{6\pi}{2\pi} = 3$ m/s.
:::

:::cek
Tali bergetar menurut $y = 0,02\sin 2\pi(3t - 0,25x)$ dalam meter dan sekon. Panjang gelombangnya …

- [x] 4 m
- [ ] 0,25 m
- [ ] 3 m
- [ ] 12 m

Petunjuk: Cocokkan $0,25x$ dengan $\dfrac{x}{\lambda}$.
Pembahasan: $\dfrac{1}{\lambda} = 0,25$, jadi $\lambda = \dfrac{1}{0,25} = 4$ m.
:::

:::cek
Tanganmu menyentak ujung tali ke bawah lebih dulu, dan gelombangnya merambat ke kanan. Rumus yang cocok …

- [ ] $y = A\sin(\omega t - kx)$
- [ ] $y = A\sin(\omega t + kx)$
- [ ] $y = -A\sin(\omega t + kx)$
- [x] $y = -A\sin(\omega t - kx)$

Petunjuk: Satu tanda untuk arah getar pertama, satu tanda untuk arah rambat.
Pembahasan: Mulai ke bawah berarti tanda di depan $A$ minus. Ke kanan berarti tanda di depan $kx$ juga minus.
:::
