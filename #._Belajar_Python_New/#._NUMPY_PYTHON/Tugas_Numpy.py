import numpy as np

produk = ["Buku", "Pulpel", "Penggaris"]
penjualan = np.array([
    [12, 15, 10, 18],
    [30, 25, 28, 35],
    [8, 10, 6, 12],
])

def laporan_penjualan(produk, penjualan):
    total_per_produk = penjualan.sum(axis=1)
    total_per_bulan = penjualan.sum(axis=0)

    print("Laporan Penjualan")
    print("=" * 30)

    for nama_produk, total in zip(produk, total_per_produk):
        print(f"{nama_produk}: {total}")

    print(f"Total semua produk: {penjualan.sum()}")

    bulan_tertinggi = np.argmax(total_per_bulan)
    produk_tertinggi = np.argmax(total_per_produk)

    print(f"Bulan dengan penjualan tertinggi: Bulan {bulan_tertinggi + 1} ({total_per_bulan[bulan_tertinggi]})")
    print(f"Produk dengan penjualan tertinggi: {produk[produk_tertinggi]} ({total_per_produk[produk_tertinggi]})")


laporan_penjualan(produk, penjualan)