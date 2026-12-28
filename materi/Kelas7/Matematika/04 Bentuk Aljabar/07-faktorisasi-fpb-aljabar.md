---
judul: Membagi dan Memfaktorkan
soal: 9
ringkas: Empat balok panjang dan delapan kubus mau disusun rapi. Paling banyak berapa baris yang sama?
pola: matematika
sampul: gambar/balok-kayu.webp
skrip: luas
lama: pembagian-aljabar-sederhana
---
## Teka-teki | Susun menjadi baris yang sama

![Mainan kayu di karpet: empat balok biru yang panjang dan delapan kubus jingga, di samping boneka beruang dan nampan kosong](gambar/balok-kayu.webp)

Ada 4 balok biru yang panjangnya $x$ dan 8 kubus jingga. Semuanya disusun menjadi persegi panjang, dan isi setiap baris harus sama.

:::tebak baris
Paling banyak berapa baris?
- 2 baris
- * 4 baris
- 8 baris
- 12 baris
terbukti: Empat baris, masing-masing berisi 1 balok dan 2 kubus. Dengan aljabar: $4x + 8 = 4(x + 2)$.
meleset: Setiap baris perlu balok, sedangkan baloknya hanya 4. Jadi paling banyak 4 baris, masing-masing 1 balok dan 2 kubus: $4x + 8 = 4(x + 2)$.
:::

## Cari polanya | Cari baris terbanyak

:::alat susun Susun balok dan kubusnya
Geser banyak barisnya sampai tidak ada yang tersisa.
misi: satu | Susun $6x + 3$ dengan baris sebanyak mungkin
misi: dua | Susun $4x + 10$ dengan baris sebanyak mungkin
misi: tiga | Susun $8x + 12$. Dua baris sudah habis, tetapi masih bisa lebih banyak
:::

## Kenapa begitu | Dari luas kembali ke panjang dan lebar

:::svg gambar/faktor-x.svg
Kedua bagian setinggi $2x$, jadi $2x$ bisa ditulis di luar kurung.
:::

## Rumus dan syaratnya | Kebalikan dari mengalikan

:::definisi Memfaktorkan
Memfaktorkan berarti menulis bentuk aljabar sebagai perkalian: $ab + ac = a(b + c)$.

Keluarkan FPB angkanya. Keluarkan juga huruf yang ada di semua suku, dengan pangkat terkecil.
:::

:::rumus Membagi dengan satu suku
$$\frac{ab + ac}{a} = b + c$$

Setiap suku dibagi. Syaratnya $a$ tidak boleh 0.
:::

## Contoh bertahap | Angka dulu, lalu hurufnya

:::bertahap
### Satu huruf
Faktorkan $10x^2 + 15x$.
1. FPB dari 10 dan 15 adalah 5.
2. Kedua suku punya $x$, jadi yang dikeluarkan $5x$.
3. $10x^2 + 15x = 5x(2x + 3)$
### Dua huruf
Faktorkan $18a^2b - 24ab^2$.
1. FPB dari 18 dan 24 adalah [[6]].
2. Kedua suku punya $a$ dan $b$, jadi yang dikeluarkan $6ab$.
3. $18a^2b : 6ab =$ [[3]]$a$
4. $24ab^2 : 6ab =$ [[4]]$b$
5. Kedua hasil bagi itu masuk ke dalam kurung, dengan tanda kurang di antaranya.
### Giliranmu
Hasil $(15y^2 + 20y) : 5y$ adalah $3y$ ditambah sebuah angka. Angka berapa?
jawab: 4
keliru: 20 | $20y$ juga dibagi $5y$.
keliru: 15 | Bagi, bukan dikurangi.
bahas: $15y^2 : 5y = 3y$ dan $20y : 5y = 4$, jadi hasilnya $3y + 4$.
:::

## Jebakan umum | Semua suku ikut dibagi

:::jebakan
### Hanya satu suku yang dibagi
salah: $\frac{6x + 9}{3} = 2x + 9$
benar: $\frac{6x + 9}{3} = 2x + 3$
Untuk $x = 1$: $15 : 3 = 5$, sedangkan $2 + 9 = 11$.
### Suku yang habis dianggap 0
salah: $7x^2 + 7x = 7x(x + 0)$
benar: $7x^2 + 7x = 7x(x + 1)$
$7x : 7x = 1$, jadi angka 1 tetap ditulis.
:::

## Cek | Uji pemahamanmu

:::cek
Bentuk faktor paling lengkap dari $14x^2 + 35x$ adalah …

- [ ] $7(2x^2 + 5x)$
- [ ] $x(14x + 35)$
- [ ] $7x(2x + 35)$
- [x] $7x(2x + 5)$

Petunjuk: Keluarkan FPB angkanya, lalu hurufnya.
Pembahasan: FPB dari 14 dan 35 adalah 7, dan kedua suku punya $x$. $14x^2 : 7x = 2x$ dan $35x : 7x = 5$.
:::

:::cek
Hasil dari $\frac{28m^2n}{4m}$ adalah …

- [x] $7mn$
- [ ] $7m^2n$
- [ ] $24mn$
- [ ] $7n$

Petunjuk: Bagi angkanya, lalu bagi hurufnya.
Pembahasan: $28 : 4 = 7$ dan $m^2 : m = m$, jadi $7mn$.
:::

:::cek
Luas persegi panjang $6x^2 + 8x$ cm² dan lebarnya $2x$ cm. Panjangnya, dalam cm, adalah …

- [ ] $3x + 8$
- [x] $3x + 4$
- [ ] $4x + 6$
- [ ] $3x^2 + 4x$

Petunjuk: Panjang sama dengan luas dibagi lebar.
Pembahasan: $6x^2 : 2x = 3x$ dan $8x : 2x = 4$, jadi panjangnya $3x + 4$ cm.
:::
