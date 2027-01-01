print ("Hello World")

print ("\n --- \n")


# variabel dasar

a = "Halo Dunia"
print (a)

b = 12
print (b)

c = 233.2
print (c)

d = True
print (d)


print ("\n --- \n")




# Cek Tipe data pemrograman

a = "Halo Dunia"
b = 12
c = 322.2
d = True

print (f"Teks   : {type (a)}")
print (f"Angka : {type (b)}")
print (f"Desimal : {type (c)}")
print (f"Boolean : {type (d)}")

print ("\n --- \n")



# Error handling

angka = -3

try:
    if angka < 0:
        raise ("tidak boleh error")

    if angka > 0:
        print (f"angka {angka} adalah positif")

    else:
        print (f"angka nol adalah netral")

except:
    print ("angka tidak boleh negatif")

