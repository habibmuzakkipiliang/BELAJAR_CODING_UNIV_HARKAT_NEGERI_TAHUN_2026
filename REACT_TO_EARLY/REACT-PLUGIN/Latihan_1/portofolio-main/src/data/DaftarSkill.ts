interface Skill {
    id: number,
    nama : string,
    proyek : string,
    deskripsi?: string,
    tahun : number,
}

export const skill: Skill[] = [
    { id: 1, nama: "Web Profil", proyek: "react", tahun: 2025 },
    { id: 2, nama: "Toko Online", proyek: "next js", deskripsi: "Toko Online Interaktif", tahun: 2020 },
    { id: 3, nama: "Blog", proyek: "rust", tahun: 2025 }
]

