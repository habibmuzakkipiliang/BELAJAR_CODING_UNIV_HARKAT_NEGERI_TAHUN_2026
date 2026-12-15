// Function dasar

function dasar () {
    console.log ("Hello World")
}

dasar ()


console.log ("\n --- batas --- \n")


function dafe () {
    console.log ("Helo Dun")
    console.log ("Halo fun")
    console.log ("Halo Fun")
    console.log ("Halo Der")
}

dafe ()


console.log ("\n --- batas --- \n")



function nama (a : string) {
    console.log (`Halo nama saya ${a} dari Kota Serang`)
}

nama ("Habib Muzakki")
nama ("Rayyan")
nama ("Hayyan")
nama ("Gon Tumur")
nama ("Nikson")
nama ("Erpan")


console.log ("\n --- batas --- \n")



// Function return dengan operasi dasar

let x : number = 10
let y : number = 5

function tambah (x : number, y : number) {
    return x + y
}

function kurang (x : number, y : number) {
    return x - y
}

function kali (x : number, y : number) {
    return x * y
}

function pangkat (x : number, y : number) {
    return x ** y
}

function bagi (x : number, y : number) {
    return x / y
}

function modulus (x : number, y : number) {
    return x % y
}

console.log ("Tambah =", tambah (x, y))
console.log ("Kurang =", kurang (x, y))
console.log ("Kali =", kali (x, y))
console.log ("Pangkat =", pangkat (x, y))
console.log ("Bagi =", bagi (x, y))
console.log ("Modulus =", modulus (x, y))


console.log ("\n --- batas --- \n")



// Fungsi dengan void string 

function cekKeranjang (daftar : string[]) : string[] {
    const keranajang = daftar.map (item => item) 
    return keranajang
}

console.log (["baju", "celana", "topi"])


console.log ("\n --- batas --- \n")



// Arrow Function

let data = () => {
    console.log ("Hello World")
}

data ()

console.log ("\n --- batas --- \n")



// Arrrow Function dengan parameter

let data_1 = (jun_1 : string) => {
    console.log (`Halo nama saya ${jun_1} dari Kota Serang Banten`)
}

data_1 ("Isko")
data_1 ("Kris")
data_1 ("Margo")
data_1 ("Erpan")
data_1 ("Jojo")

console.log ("\n --- batas --- \n")



// Arrow Fungsi dengan return

let fun_1 = (gun : string) => {
    return `Halo nama saya ${gun} dari kota `
}

console.log (fun_1 ("Gun"))
console.log (fun_1 ("Fun"))


console.log ("\n --- batas --- \n")



// Function Declaration

let fn = function () {
    console.log ("Ini expression")
}

fn ()

console.log ("\n --- batas --- \n")



// Arrow Function

let arrowFun = () => console.log ("Halo Dunia")

arrowFun ()

console.log ("\n --- batas --- \n")