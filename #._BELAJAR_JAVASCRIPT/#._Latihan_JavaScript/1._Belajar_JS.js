console.log ("hello world")


console.log ("\n --- batas --- \n")



// variabel dasar

var f = "Halo JKT48"
var d = "Halo Dun"
var e = "Halo Fans JKT48"
var s = "Halo Wota JKT48"

console.log (f)
console.log (d)
console.log (e)
console.log (s)


console.log ("\n --- batas -- \n")



// variabel dasar

var dasar = "Halo Dunia"
let dasar_1 = "Halo Dunia"
const dasar_2  = 12

console.log (dasar)

console.log (dasar_1)
console.log (dasar_2)


console.log ("\n --- batas --- \n")



// Tipe data pemrograman JS

var teks = "Halo Dunia ku"
var angka = 12
var desimal = 1.1
var cek = true

console.log ("Teks =", teks)
console.log ("Angka =", angka)
console.log ("Desimal =", desimal)
console.log ("Cek =", cek)

console.log ("\n --- batas --- \n")


// Cek Tipe data pemrograman JS

console.log ("Teks =", typeof (teks))
console.log ("Angka =",typeof (angka))
console.log ("Desimal =", typeof (desimal))
console.log ("Cek =", typeof (cek))

console.log ("\n --- batas --- \n")


// Fungsi dasar dengan operator dasar

var x = 10
var y = 5

function tambah (x, y) {
    return x + y
}

function kurang (x, y) {
    return x - y
}

function kali (x, y) {
    return x * y
}

function pangkat (x, y) {
    return x ** y
}

function modulus (x, y) {
    return x % y
}

console.log ("Tambah =", tambah (x, y))
console.log ("Kurang =", kurang (x, y))
console.log ("Kali =", kali (x, y))
console.log ("Pangkat =", pangkat (x, y))
console.log ("Modulus =", modulus (x, y))

console.log ("\n --- batas --- \n")



// Fungsi dasar

function dasar_k () {
    console.log ("Helo Dunia")
}

dasar_k ()


console.log ("\n --- batas --- \n")



// Fungsi dengan parameter

function nama (halo) {
    console.log (`Halo nama saya ${halo} dari kota Jakarta`)
}

nama ("Hayyan")
nama ("Rayyan")
nama ("Fayyan")
nama ("Johan")
nama ("Yundai")


console.log ("\n --- batas --- \n")



// Function dasar dengan parameter

function nama_1 (halo_1, kota) {
    console.log (`Halo saya ${halo_1} dari ${kota} dan ingin belajar Coding`)
}

nama_1 ("Hayyan", "jakarta")
nama_1 ("Rayyan", "Semarang")
nama_1 ("Michie", "Jogja")
nama_1 ("Royyan", "Fayyan")
nama_1 ("Fayyan", "Surabaya")


console.log ("\n --- batas --- \n")



// Arrow Fungsi 

var data = () => {
    console.log ("Hao Dunia")
}

data ()


console.log ("\n --- batas --- \n")



// Arrow Function 

var data_t = (kop_1) => {
    console.log (`Halo nama saya ${kop_1} dari Kota Jakarta Timur`)
}

data_t ("Hun")
data_t ("Jun")
data_t ("Gun")
data_t ("Ferst")
data_t ("Jon")
data_t ("Hun")


console.log ("\n --- batas --- \n")


// Switch Case dengan string

var lampu = "merah"

switch (lampu) {

    case "merah":
        console.log ("Warna merah")
        break

    case "kuning":
        console.log ("Warna kuning")
        break

    case "hijau":
        console.log ("Warna hijau")
        break
    
    default:
        console.log ("Warna lain")
}

console.log ("\n --- batas --- \n")




// Switch Case dengan Number 

var angka = 4

switch (angka) {

    case 1:
        console.log (1)
        break

    case 2:
        console.log (2)
        break

    case 3:
        console.log (3)
        break

    case 4:
        console.log (4)
        break
    
    case 5:
        console.log (5)
        break

    default:
        console.log ("Angka lain")
}

console.log ("\n --- batas --- \n")



// Percabangan dasar

var angka_random = 4

if (angka_random > 0) {
    console.log (`Angka positif, angka = ${angka_random}`)
}

else {
    console.log (`Angka negatif, angka = ${angka_random}`)
}

console.log ("\n --- batas --- \n")



// Percabangan Lanjutan

var angka_lain = -4

if (angka_lain > 0) {
    console.log (`Angka positif, angka = ${angka_lain}`)
}

else if (angka_lain < 0) {
    console.log (`Angka negatif, angka = ${angka_lain}`)
}

else {
    console.log (`Angka nol, angka = ${angka_lain}`)
}


console.log ("\n --- batas --- \n")




// For Dasar

for (a = 0; a < 10; a++) {
    console.log (`Urutan ke - ${a}`)
}

console.log ("\n --- batas --- \n")



// For Array

var buah = [
    "mangga",
    "apel",
    "pepaya",
    "lengkeng",
    "buah naga",
]

for (a of buah) {
    if (a == "lengkeng") {
        continue
    }

    console.log (a)
}

console.log ("\n --- batas --- \n")



// While dasar

var b = 1

while (b < 10) {
    console.log (`Urutan ke - ${b}`)
    b++
}

console.log ("\n --- batas --- \n")



// While dasar

var k = 10

while (k > 0) {
    console.log (`Urutan ke - ${k}`)
    k--
}

console.log ("\n --- batas --- \n")



// Do While

var g = 1

do {
    console.log (`Urutan ke - ${g}`)
    g++
}

while (g < 10)


console.log ("\n --- batas --- \n")



// Error Handling JS

try {
    var a = 10 / ang
    console.log (a)
}

catch (Error) {
    console.log ("Gagal")
}

finally {
    console.log ("Selesai")
}


console.log ("\n --- batas --- \n")



// Array 

var myOshi = [
    "Gracie JKT48",
    "Aralie JKT48",
    "Lily JKT48",
    "Michie JKT48",
    "Fritzy JKT48",
    "Lana JKT48",
]

myOshi.push ("Erine JKT48")
myOshi.push ("Oline JKT48")
myOshi.push ("Nayla JKT48")
myOshi.push ("Delynn JKT48")

for (a = 0; a < myOshi.length; a++) {
    console.log (myOshi [a])
}

console.log ("\n --- batas --- \n")



// Object 

const data_s = {
    "nama" : "Habib Muzakki",
    "panggilan" : "Habib",
    "marga" : "Piliang",
    "kelas" : "1B",
    "usia" : 19,
    "tinggi badan" : "170 cm",
    "asal daerah" : "Kota Serang, Banten",
    "asal sekolah" : "MAN 2 KOTA SERANG",
    "jurusan sma" : "Agama (Kelas 10 sampai kelas 12)",
    "coding" : "HTML, CSS, Bootstrap, JS, TS, dan Python",
    "jurusan kuliah" : "D4 Teknik Informatika",
    "fakultas kuliah" : "Sekolah Vokasi",
    "kampus kuliah" : "Universitas Harkat Negeri",
    "oshi" : [
        "\n Gracie JKT48",
        "\n Aralie JKT48",
        "\n Lily JKT48",
        "\n Michie JKT48",
        "\n Fritzy JKT48",
        "\n Lana JKT48 ",
    ]
}

for (let key in data_s) {
    console.log (`${key} : ${data_s [key]}`)
}

console.log ("\n --- batas --- \n")