import numpy as np

produk = ["Buku", "Pulpel", "Penggaris"]
penjualan = np.array([
    [12, 15, 10, 18],
    [30, 25, 28, 35],
    [8, 10, 6, 12],
])

def laporan_penjualan (produk, penjualan):

    print (f"Total : {produk.sum()}")
    print (f"")