# Fungsi Def dengan bioskop sederhana

def bioskop_sederhana ():

    popcorn = 4000
    aqua = 3000
    tiket = 40000

    nama1 = str (input ("Masukkan nama 1 kamu = "))
    nama2 = str (input ("Masukkan nama 2 kamu = "))
    nama3 = str (input ("Masukkan nama 3 kamu = "))

    j_popcorn = int (input ("Masukkan jumlah popcorn = "))
    j_aqua = int (input ("Masukkan jumlah aqua = "))
    j_tiket = int (input ("Masukkan jumlah tiket = "))

    a1 = j_aqua * aqua
    a2 = j_popcorn * popcorn
    a3 = j_tiket * tiket

    uang_kamu = int (input ("Masukkan uang kamu sekarang = "))

    total = a1 + a2 + a3

    kembalian = uang_kamu - total

    cek = uang_kamu > total

    print (f"""
    ===========================================================

    \t RINCIAN DETAIL SEMUA BIAYA KAMU 

    ==========================================================

    \n Total biaya              : {total}
    \n uang kamu sekarang       : {uang_kamu}
    \n Kembalian uang kamu      : {kembalian}
    \n Cek uang kamu            : {cek}
    """)


bioskop_sederhana ()