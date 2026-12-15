// Interface

interface Mahasiswa {
    nama: string
    semester: string
    lulus: boolean
}

const mahasiswa: Mahasiswa[] = [
    { nama: 'Dion', semester: '8', lulus: true },
    { nama: 'Fikri', semester: '2', lulus: false },
    { nama: 'Rayyan', semester: '3', lulus: true },
]

const cekHadir = mahasiswa.filter((mhs) => mhs.lulus)
console.log(cekHadir)

const mahasiswa1: Mahasiswa = { nama: 'Dion', semester: '8', lulus: true }
const mahasiswa2: Mahasiswa = { nama: 'Fikri', semester: '2', lulus: false }
const mahasiswa3: Mahasiswa = { nama: 'Dion', semester: '3', lulus: true }

function halamanTes({ nama, lulus }: Mahasiswa): string {
    return `Halo nama saya ${nama} dan status = ${lulus}`
}

const simpanData_1: Mahasiswa[] = [mahasiswa1, mahasiswa2, mahasiswa3]
const prosesData_1 = simpanData_1.map((mhs) => halamanTes(mhs))
console.log(prosesData_1)
