const daftarNilai : number[] =  [90, 80, 70]
const cekNilai = daftarNilai.map ((nilai) => `Nilai : ${nilai}`)
console.log (cekNilai)


console.log ("\n --- batas --- \n")



// Filter 

interface Karyawan {
    nama : String,
    divisi : String,
    berangkat : boolean,
}

const karyawan : Karyawan[] = [
    {nama : 'dika', divisi : 'kreatif', berangkat : true},
    {nama : 'nikson', divisi : 'logistik', berangkat : false},
    {nama : 'erpan', divisi : 'Dokumentasi', berangkat : true},
]

const cekAbsen = karyawan.filter ((item) => item.berangkat)
console.log (cekAbsen)

console.log ("\n --- batas --- \n")



const Karyawan1 : Karyawan = {nama : "Dika", divisi : "HRD", berangkat : true}
const Karyawan2 : Karyawan = {nama : "Nikson", divisi : "Front End", berangkat : false}
const Karyawan3 : Karyawan = {nama : "Erpan", divisi : "Back End", berangkat : true}

function halamanAbsen ({nama, berangkat}: Karyawan): string {
    return `Halo ${nama} | absen ${berangkat}`
}

const simpanData : Karyawan[] = [Karyawan1, Karyawan2, Karyawan3]
const prosesData = simpanData.map ((k) => halamanAbsen (k))
console.log (prosesData)
