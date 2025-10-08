# Modul Genetic Algorithm
import random
import math
import pandas as pd

def genetic(input_data):
    print("Genetic Algorithm module")
    # print("Input data:", input_data)

    # Inisiasi State

    """
    Bentuk State:
    {
      "kode": "IF3071_K01",
      "ruangan": "7609",
      "waktu": ["Senin", 9],  # jam mulai
      "durasi": 3,            # tergantung sks bisa 2 atau 3
      "dosen": "DosenA"
    }
    """

    # Inisialisasi Acak
    state = []
    newData = {}
    hari = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat"]

    for key in input_data["kelas_mata_kuliah"]:

        max_itter = key["sks"]/2
        
        newData["kode"] = key["kode"]
        newData["ruangan"] = []
        newData["waktu"] = []
        newData["durasi"] = []
        newData["dosen"] = []
        for i in range(1,(math.ceil(max_itter) + 1)):
            newData["ruangan"].append(random.choice(input_data["ruangan"])["kode"])
            if i == math.ceil(max_itter):
                if max_itter % 1 == 0:
                    newData["durasi"].append(2)
                    newData["waktu"].append([random.choice(hari), ((random.choice(range(0, 5))*2) + 7)+ (random.choice([0,1]))])
                else:
                    newData["durasi"].append(1)
                    newData["waktu"].append([random.choice(hari), random.choice(range(7, 17))])
            else:
                newData["durasi"].append(2)
                newData["waktu"].append([random.choice(hari), ((random.choice(range(0, 5))*2) + 7)+ (random.choice([0,1]))])
            # newData["dosen"] = random.choice(input_data["dosen"])["nama"]

        state.append(newData.copy())
        newData.clear()

    # Debugging, tampilkan dalam gambar tabel

    df = pd.DataFrame(state)
    print(df)
