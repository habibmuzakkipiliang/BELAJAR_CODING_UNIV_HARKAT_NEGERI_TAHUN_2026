print ("Hello World")


print ("\n --- \n")


# fungsi dengan data biodata lengkap

def biodata_lengkap ():

    data = {
        "nama" : "Habib Muzakki",
        "kelas" : "1B",
        "Fakultas" : "Sekolah Vokasi",
        "Jurusan" : "D4 Teknik Informatika",
        "skill" : [
            "HTML",
            "CSS",
            "JavaScript",
            "Python",
        ],
        "platform" : [
            "Github",
            "Vercel",
            "Netlify",
        ]
    }

    for key in data:
        print (f"{key} : {data [key]}")

biodata_lengkap ()
