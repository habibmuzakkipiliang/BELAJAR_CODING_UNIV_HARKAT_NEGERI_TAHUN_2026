interface Skill {
    id: number,
    judul: string,
    proyek: string,
    deskripsi?: string,
    tahun: number,
}

export const skill: Skill[] = [
    { id: 1, judul: "Web Profil", proyek: "react", tahun: 2025 },
    { id: 2, judul: "Toko Online", proyek: "next.js", deskripsi: "Toko online interakitf", tahun: 2026 },
    { id: 3, judul: "Blog", proyek: "Rust", tahun: 2026 }
]