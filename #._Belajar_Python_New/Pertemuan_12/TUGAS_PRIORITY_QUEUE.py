print (f"""
=============================================================

\t TUGAS PRIORITY QUEUE PYTHON \t
\t Matkul : Pengantar Pemrograman \t
\t Dosen  : Irfan Triadi Saputra, S.Tr.Kom \t

=============================================================
""")

print ("\n --- \n")


# Biodata lengkap saya Habib Muzakki

nama_lengkap = "Habib Muzakki"
nama_panggilan = "Habib"
nim = 26090040
asal_daerah = "Kota Serang, Banten"
prodi = "D4 Teknik Informatika"
fakultas = "Sekolah Vokasi"
univ = "Universitas Harkat Negeri Tegal"
kampus = "Kampus 1 Mataram Harkat Negeri Tegal"
semester = 1
kelas = "1B"
platform = ["Github", "LinkedIn", "Youtube", "Instagram"]
hosting = ["Github Pages", "Vercel", "Netlify"]
asal_sekolah_sma = "MAN 2 KOTA SERANG"
jurusan_sekolah_sma = "Agama"
ukm_kuliah = "Formasi (Forum Mahasiswa Islam)"
github = "github.com/habibmuzakkipiliang"
linkedin = "linkedin.com/in/habib-muzakki-piliang"
instagram = "instagram.com/habib.muzakki.piliang"
youtube = "youtube.com/@habib_muzakki_piliang"


biodata_lengkap = f"""
====================================================

\t PROFIL LENGKAP HABIB MUZAKKI \t

====================================================

\n - Nama lengkap       : {nama_lengkap}
\n - Nama panggilan     : {nama_panggilan}
\n - NIM                : {nim}
\n - Prodi              : {prodi}
\n - Fakultas           : {fakultas}
\n - Univ               : {univ}
\n - Kampus             : {kampus}
\n - Kelas              : {kelas}
\n - Platform           : {platform}
\n - Hosting            : {hosting}
\n - Asal sekolah SMA   : {asal_sekolah_sma}
\n - GitHub             : {github}
\n - LinkedIn           : {linkedin}
\n - Instagram          : {instagram}
\n - YouTube            : {youtube}
"""
print (biodata_lengkap)

print ("\n ---- \n")



print (f"""
======================================================================

\t Studi Kasus tentang Prioritas Kegiatan di rumah \t

======================================================================
""")

# Impor Queue supaya mudah dijalankan dan mudah akses ke Keyword milik Queue

import queue  

def proses_antrean ():
    antrean = queue.PriorityQueue () 

    antrean.put ((5, "Main game"))
    antrean.put ((2, "Kerjain PR mendesak"))
    antrean.put ((1, "Ngoding Python"))
    antrean.put ((3, "Kegiatan UKM Formasi Rohis Kampus"))
    antrean.put ((4, "Makan siang"))

    while not antrean.empty ():
        prioritas, tugas = antrean.get ()
        print(f"Prioritas : {prioritas}. {tugas}")

proses_antrean ()