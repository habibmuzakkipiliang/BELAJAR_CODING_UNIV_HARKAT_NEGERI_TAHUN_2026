stack = ["A", "B", "C"]
diambil = stack.pop ()
print (f"Diambil : {diambil}")
print (f"Sisa : {stack}")
diambil = stack.pop ()
print (f"Diambil : {diambil}")
print (f"Sisa : {stack}")

print ("\n --- batas --- \n")


stack = []

try:
    stack.pop ()

except IndexError as e:
    print (f"IndexError : {e}")

print ("\n --- \n")


stack = ["Buku A", "Buku B", "Buku C"]

print (f"Teratas : {stack[-1]}")
print (f"Isi     : {stack}")
print (f"Jumlah  : {len(stack)}")

print ("\n --- \n")



stack = ["A", "B", "C"]

while stack:
    print (f"Keluar  : {stack.pop()}")
print (f"Sisa  :  {stack}")

print ("\n --- \n")


stack = ["Nikson", "Erpan", "Isko", "Aslan"]

for i in stack:
    print (f"Keluar   : {stack.pop()}")
print (f"Sisa : {stack}")
print (f"Daftar : {i}")

print ("\n --- \n")



def tekan_back (riwayat):
    if len (riwayat) > 1:
        riwayat.pop()
    return riwayat[-1]

riwayat = ["Beranda", "Berita", "Artikel"]
print (f"Sekarang di    : {riwayat [-1]}")
print (f"Back ke -      : {tekan_back (riwayat)}")
print (f"Back ke -      : {tekan_back (riwayat)}")
print (f"Back ke -      : {tekan_back (riwayat)}")


print ("\n --- \n")


from collections import deque

antrean = deque()
antrean.append("Ani")
antrean.append("Budi")
antrean.append("Citra")
antrean.popleft()
print (antrean)
print (len (antrean))