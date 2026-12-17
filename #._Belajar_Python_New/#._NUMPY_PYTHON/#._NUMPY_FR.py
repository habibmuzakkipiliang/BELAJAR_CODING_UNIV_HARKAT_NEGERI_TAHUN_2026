import numpy as np

nilai = np.array ([
    "Halo Dunia yang indah",
    "Halo JKT48",
    "Halo Farway",
    "Halo Joe Kal",
    "Halo Bucin TV",
])

nilai = np.insert(nilai, 1, "Halo Fun") 
nilai = np.insert(nilai, 2, "Halo Fer")
nilai = np.insert(nilai, 3, "Halo Yun")
nilai = np.append(nilai, "Halo Irfan")
nilai = np.append(nilai, "Halo Fanic")

for h in nilai:
    print (h)


