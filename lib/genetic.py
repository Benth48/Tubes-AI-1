"""
Nama : Anas Fathurrahman
NIM  : 13222033

"""


# Modul Genetic Algorithm
import random
import math
import pandas as pd

# Fitness function
def fitness(state, input_data=None):
    fitness_score = 0 # smaller is the best

    # cek apakah ada ruangan yang bentrok
    for i in range(len(state)): # untuk setiap kelas acuan
        for j in range(len(state[i]["waktu"])): # untuk setiap waktu kelas acuan
            for k in range (state[i]["durasi"][j]): # untuk setiap durasi kelas acuan

                waktu_acuan = state[i]["waktu"][j].copy()
                waktu_acuan[1] += k

                for l in range(i, len(state)): # untuk setiap kelas pembanding termasuk kelas acuan untuk setiap durasi
                    
                    itter = 0
                    if i == l:
                        itter = j + 1
                    else:
                        itter = 0

                    for m in range(itter, len(state[l]["waktu"])): # untuk setiap waktu kelas pembanding
                        for n in range(state[l]["durasi"][m]): # untuk setiap durasi kelas pembanding
                            waktu_pembanding = state[l]["waktu"][m].copy()
                            waktu_pembanding[1] += n
                            if (waktu_acuan == waktu_pembanding) and (state[i]["ruangan"][j] == state[l]["ruangan"][m]):
                                # Hitung fitness untuk masing masing kelas
                                for o in range(len(input_data["mahasiswa"])):
                                    daftar_mk = input_data["mahasiswa"][o]["daftar_mk"]
                                    prioritas = input_data["mahasiswa"][o]["prioritas"]
                                    if (state[i]["kode"] in daftar_mk) and (state[l]["kode"] in daftar_mk):
                                        for p in range(len(daftar_mk)):
                                            if daftar_mk[p] == state[i]["kode"] or daftar_mk[p] == state[l]["kode"]:
                                                if prioritas[p] == 1:
                                                    fitness_score += 1.75
                                                elif prioritas[p] == 2:
                                                    fitness_score += 1.5
                                                elif prioritas[p] == 3:
                                                    fitness_score += 1.25
                                                else:
                                                    fitness_score += 1

                                # print konflik
                                print("bentrok", state[i]["kode"], "dan", state[l]["kode"], "waktu", waktu_acuan, "ruangan", state[i]["ruangan"][j])
    

    # Cek Apakah ada mahasiswa yang bentrok
    for i in range(len(input_data["mahasiswa"])):
        print("untuk mahasiswa", input_data["mahasiswa"][i]["nim"])
        daftar_mk = input_data["mahasiswa"][i]["daftar_mk"]
        jadwal_mahasiswa = []

        print("daftar mk:", daftar_mk)

        # Membuat jadwal mahasiswa
        for j in range(len(daftar_mk)):
            mk = daftar_mk[j]
            for kelas in state:
                if kelas["kode"] == mk:
                    for k in range(len(kelas["waktu"])):
                        for l in range(kelas["durasi"][k]):
                            waktu_kelas = kelas["waktu"][k].copy()
                            waktu_kelas[1] += l
                            jadwal_mahasiswa.append([kelas["kode"], waktu_kelas])
        
        # print("jadwal mahasiswa:", jadwal_mahasiswa)

        # Cek bentrok di jadwal mahasiswa
        for a in range(len(jadwal_mahasiswa)):
            for b in range(a + 1, len(jadwal_mahasiswa)):
                if jadwal_mahasiswa[a][1] == jadwal_mahasiswa[b][1]:
                    fitness_score += 2
                    print("bentrok", input_data["mahasiswa"][i]["nim"], jadwal_mahasiswa[a][0], "dan", jadwal_mahasiswa[b][0], "waktu", jadwal_mahasiswa[a][1])

    # cek apakah ada kelas yang overload
    for i in range(len(state)):
        for j in range(len(state[i]["ruangan"])):
            for k in range(len(input_data["ruangan"])):
                if state[i]["ruangan"][j] == input_data["ruangan"][k]["kode"]:
                    if state[i]["jumlah_mahasiswa"] > input_data["ruangan"][k]["kuota"]:
                        fitness_score += (state[i]["jumlah_mahasiswa"] - input_data["ruangan"][k]["kuota"])
                        print("overload", state[i]["kode"], "jumlah mahasiswa", state[i]["jumlah_mahasiswa"], "kuota ruangan", input_data["ruangan"][k]["kuota"], "ruangan", state[i]["ruangan"][j])
                    
    # cek apakah ada kelas yang di satu hari terdapat 2 sesi yang sama namum terpisah dan ruangan berbeda
    for i in range(len(state)):
        for j in range(len(state[i]["waktu"])):
            for k in range(j + 1, len(state[i]["waktu"])):
                if state[i]["waktu"][j][0] == state[i]["waktu"][k][0]:

                    # cek apakah ruangan berbeda
                    if state[i]["ruangan"][j] != state[i]["ruangan"][k]:
                        fitness_score += 10
                        print("ruangan berbeda", state[i]["kode"], "hari", state[i]["waktu"][j][0], "sesi", state[i]["waktu"][j][1], "dan", state[i]["waktu"][k][1], "ruangan", state[i]["ruangan"][j], "dan", state[i]["ruangan"][k])

                    # cek apakah sesi terpisah
                    if state[i]["waktu"][j][1] < state[i]["waktu"][k][1]:
                        if state[i]["waktu"][j][1] + state[i]["durasi"][j] != state[i]["waktu"][k][1]:
                            fitness_score += 5
                            print("terpisah", state[i]["kode"], "hari", state[i]["waktu"][j][0], "sesi", state[i]["waktu"][j][1], "dan", state[i]["waktu"][k][1])
                    else:
                        if state[i]["waktu"][k][1] + state[i]["durasi"][k] != state[i]["waktu"][j][1]:
                            fitness_score += 5
                            print("terpisah", state[i]["kode"], "hari", state[i]["waktu"][j][0], "sesi", state[i]["waktu"][j][1], "dan", state[i]["waktu"][k][1])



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
        newData["jumlah_mahasiswa"] = key["jumlah_mahasiswa"]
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

    print("Initial state:", state)
    # Debugging, tampilkan dalam gambar tabel
    df = pd.DataFrame(state)
    print(df)

    print("Fitness awal:", fitness(state, input_data))
