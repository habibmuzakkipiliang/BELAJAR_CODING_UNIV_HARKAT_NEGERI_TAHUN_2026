# studi kasus warung nasi dengan fungsi

def warung_nasi ():

    nasi_ayam = 10000
    minum = 5000
    nasi_goreng = 6000
    nasi_ayam_bakar = 5000
    nasi_merah = 3000
    nasi_ayam_rendang = 6000

    nama1 = str (input ("Masukkan nama 1 = "))
    nama2 = str (input ("Masukkan nama 2 = "))
    nama3 = str (input ("Masukkan nama 3 = "))

    j_nasi_goreng = int (input ("Masukkan nasi goreng nya = ")
    )
    j_minum = int (input ("Masukkan jumlah minum = "))
    j_nasi_ayam_bakar= int (input ("Masukkan nasi ayam bakar = "))
    j_nasi_merah = int (input ("Masukkan nasi ayam merah = "))
    j_nasi_ayam_rendang = int (input ("Masukkan nasi ayam rendang = "))
    j_nasi_ayam = int (input ("Masukkan nasi ayam = "))

    a1 = nasi_ayam * j_nasi_ayam
    a2 = minum * j_minum
    a3 = nasi_ayam_bakar * j_nasi_ayam_bakar
    a4 = nasi_ayam_rendang * nasi_ayam_rendang
    a5 = nasi_merah * j_nasi_merah
    a6 = nasi_goreng * j_nasi_goreng

    total = a1 + a2 + a3 + a4 + a5 + a6 

    uang_kamu = int (input ("Masukkan uang kamu saat ini = "))

    kembalian = uang_kamu - total

    cek = uang_kamu > total

    print (f"""
    ==================================================
    \t RINCIAN UANG KAMU SECARA DETAIL \t
    =================================================
    \n Nama 1                  : {nama1}
    \n Nama 2                  : {nama2}
    \n Nama 3                  : {nama3}
    \n Total uang              : {total}
    \n uang kamu sekarang      : {uang_kamu}
    \n Kembalian uang          : {kembalian}
    \n Cek uang                : {cek}
    """)

warung_nasi ()


print ("\n --- batas --- \n")
