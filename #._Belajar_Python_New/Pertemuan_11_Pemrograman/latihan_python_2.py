def tambah_produk (produk, nama, harga):

    if nama not in produk:
        produk [nama] = harga
        print (f"produk {nama} berhasil ditambahkan")

    else:
        print (f"Produk {nama} sudah ada dalam daftar")

produk = {
    "laptop" : 8000000,
    "smartphone" : 5000000,
}

tambah_produk (produk, "Table", 3000000)
tambah_produk (produk, "Laptop", 9000000)

print (produk)

