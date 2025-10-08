# Modul Genetic Algorithm
import random
import math
import pandas as pd

def fitness(state):

    fitness_score = 0 # smaller is best

    # cek apakah ada konflik
    for i in range(len(state)): # untuk setiap kelas acuan
        for j in range(len(state[i]["waktu"])): # untuk setiap waktu kelas acuan
            for k in range (state[i]["durasi"][j]): # untuk setiap durasi kelas acuan

                waktu_acuan = state[i]["waktu"][j]
                waktu_acuan[1] += k

                for l in range(i, len(state)): # untuk setiap kelas pembanding termasuk kelas acuan untuk setiap durasi
                    
                    itter = 0
                    if i == l:
                        itter = j + 1
                    else:
                        itter = 0

                    for m in range(itter, len(state[l]["waktu"])): # untuk setiap waktu kelas pembanding
                        for n in range(state[l]["durasi"][m]): # untuk setiap durasi kelas pembanding
                            waktu_pembanding = state[l]["waktu"][m]
                            waktu_pembanding[1] += n
                            if (waktu_acuan == waktu_pembanding) and (state[i]["ruangan"][j] == state[l]["ruangan"][m]):
                                fitness_score += 1
                                print("Conflict detected between", state[i]["kode"], "and", state[l]["kode"], "at", waktu_acuan, "in room", state[i]["ruangan"][j])



    return fitness_score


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
      "durasi": 3,            # tergantung sks bisa 2 atau 3, atau lebih sih sebenarnya tapi kayaknya ga mungkin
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
                    newData["waktu"].append([random.choice(hari), random.choice(range(7, 18))])
            else:
                newData["durasi"].append(2)
                newData["waktu"].append([random.choice(hari), ((random.choice(range(0, 5))*2) + 7)+ (random.choice([0,1]))])
            # newData["dosen"] = random.choice(input_data["dosen"])["nama"]

        state.append(newData.copy())
        newData.clear()

    # Debugging, tampilkan dalam gambar tabel

    df = pd.DataFrame(state)
    print(df)

    print("Fitness awal:", fitness(state))
