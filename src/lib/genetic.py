"""
Nama : Anas Fathurrahman
NIM  : 13222033

"""


# Modul Genetic Algorithm
import random
import math
import pandas as pd
import copy
import time
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator
import os
import statistics

# Fitness function
def fitness(state, input_data=None):
    fitness_score = 0 # smaller is the best

    # cek apakah ada ruangan yang bentrok
    for i in range(len(state)): # untuk setiap kelas acuan
        for j in range(len(state[i]["waktu"])): # untuk setiap waktu kelas acuan
            for k in range (state[i]["durasi"][j]): # untuk setiap durasi kelas acuan

                waktu_acuan = copy.deepcopy(state[i]["waktu"][j])
                waktu_acuan[1] += k

                for l in range(i, len(state)): # untuk setiap kelas pembanding termasuk kelas acuan untuk setiap durasi
                    
                    itter = 0
                    if i == l:
                        itter = j + 1
                    else:
                        itter = 0

                    for m in range(itter, len(state[l]["waktu"])): # untuk setiap waktu kelas pembanding
                        for n in range(state[l]["durasi"][m]): # untuk setiap durasi kelas pembanding
                            waktu_pembanding = copy.deepcopy(state[l]["waktu"][m])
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
                                # print("bentrok", state[i]["kode"], "dan", state[l]["kode"], "waktu", waktu_acuan, "ruangan", state[i]["ruangan"][j])
    

    # Cek Apakah ada mahasiswa yang bentrok
    for i in range(len(input_data["mahasiswa"])):
        # print("untuk mahasiswa", input_data["mahasiswa"][i]["nim"])
        daftar_mk = input_data["mahasiswa"][i]["daftar_mk"]
        jadwal_mahasiswa = []

        # print("daftar mk:", daftar_mk)

        # Membuat jadwal mahasiswa
        for j in range(len(daftar_mk)):
            mk = daftar_mk[j]
            for kelas in state:
                if kelas["kode"] == mk:
                    for k in range(len(kelas["waktu"])):
                        for l in range(kelas["durasi"][k]):
                            waktu_kelas = copy.deepcopy(kelas["waktu"][k])
                            waktu_kelas[1] += l
                            jadwal_mahasiswa.append([kelas["kode"], waktu_kelas])
        
        # print("jadwal mahasiswa:", jadwal_mahasiswa)

        # Cek bentrok di jadwal mahasiswa
        for a in range(len(jadwal_mahasiswa)):
            for b in range(a + 1, len(jadwal_mahasiswa)):
                if jadwal_mahasiswa[a][1] == jadwal_mahasiswa[b][1]:
                    fitness_score += 2
                    # print("bentrok", input_data["mahasiswa"][i]["nim"], jadwal_mahasiswa[a][0], "dan", jadwal_mahasiswa[b][0], "waktu", jadwal_mahasiswa[a][1])

    # cek apakah ada kelas yang overload
    for i in range(len(state)):
        for j in range(len(state[i]["ruangan"])):
            for k in range(len(input_data["ruangan"])):
                if state[i]["ruangan"][j] == input_data["ruangan"][k]["kode"]:
                    if state[i]["jumlah_mahasiswa"] > input_data["ruangan"][k]["kuota"]:
                        fitness_score += (state[i]["jumlah_mahasiswa"] - input_data["ruangan"][k]["kuota"]) * state[i]["durasi"][j]
                        # print("overload", state[i]["kode"], "jumlah mahasiswa", state[i]["jumlah_mahasiswa"], "kuota ruangan", input_data["ruangan"][k]["kuota"], "ruangan", state[i]["ruangan"][j])
                    
    # cek apakah ada kelas yang di satu hari terdapat 2 sesi yang sama namum terpisah dan ruangan berbeda
    for i in range(len(state)):
        for j in range(len(state[i]["waktu"])):
            for k in range(j + 1, len(state[i]["waktu"])):
                if state[i]["waktu"][j][0] == state[i]["waktu"][k][0]:

                    # cek apakah ruangan berbeda
                    if state[i]["ruangan"][j] != state[i]["ruangan"][k]:
                        fitness_score += 10
                        # print("ruangan berbeda", state[i]["kode"], "hari", state[i]["waktu"][j][0], "sesi", state[i]["waktu"][j][1], "dan", state[i]["waktu"][k][1], "ruangan", state[i]["ruangan"][j], "dan", state[i]["ruangan"][k])

                    # cek apakah sesi terpisah dan ada jeda
                    waktu_antara = []
                    if state[i]["waktu"][j][1] < state[i]["waktu"][k][1]:
                        # Cek apakah dua sesi terpisah                            
                        for l in range(state[i]["waktu"][j][1] + state[i]["durasi"][j], state[i]["waktu"][k][1]):
                            waktu_antara.append(l)
                    else:
                        for l in range(state[i]["waktu"][k][1] + state[i]["durasi"][k], state[i]["waktu"][j][1]):
                            waktu_antara.append(l)
                    
                    for l in range(len(state[i]["waktu"])):
                        if l != j and l != k:
                            for m in range(state[i]["durasi"][l]):
                                waktu_kelas = copy.deepcopy(state[i]["waktu"][l])
                                waktu_kelas[1] += m
                                if waktu_kelas[1] in waktu_antara:
                                    waktu_antara.remove(waktu_kelas[1])
                    
                    if len(waktu_antara) > 0:
                        fitness_score += 5
                        # print("sesi terpisah", state[i]["kode"], "hari", state[i]["waktu"][j][0], "sesi", state[i]["waktu"][j][1], "dan", state[i]["waktu"][k][1], "ruangan", state[i]["ruangan"][j], "dan", state[i]["ruangan"][k])


    return fitness_score


# Genetic Mutate
def mutate(state, input_data=None):

    new_state = copy.deepcopy(state)
    index_target = random.randint(0, len(new_state)-1)

    # menentukan tipe mutasi
    mutation_type = random.choice(["ruangan", "hari", "jam"])

    if mutation_type == "ruangan":
        target_ruangan = random.randint(0, len(new_state[index_target]["ruangan"])-1)
        new_state[index_target]["ruangan"][target_ruangan] = random.choice(input_data["ruangan"])["kode"]
    elif mutation_type == "hari":
        index_waktu = random.randint(0, len(new_state[index_target]["waktu"])-1)
        hari = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat"]
        # hapus hari yg sama, agar ga duplikasi
        hari.pop(hari.index(new_state[index_target]["waktu"][index_waktu][0]))
        new_state[index_target]["waktu"][index_waktu][0] = random.choice(hari)
    elif mutation_type == "jam":
        index_waktu = random.randint(0, len(new_state[index_target]["waktu"])-1)
        # pisahkan untuk tipe 2 dan 1 jam
        if new_state[index_target]["durasi"][index_waktu] == 1:
            new_state[index_target]["waktu"][index_waktu][1] = random.choice(range(7, 17))
        else:
            new_state[index_target]["waktu"][index_waktu][1] = random.choice(range(7, 16))

    return new_state




""" 
Genetic Swap (Metode Rank)
- Melakukan penukaran maksimum 50% populasi
- melakukan penukaran secara acak
- Melakukan penukaran pada level kode mata kuliah
- Membuat mutasi baru
- Mengembalikan populasi baru dengan ukuran yang sama
- Mengurutkan populasi berdasarkan fitness
- Memiliki keunggulan memiliki kecepatan konvergensi yang lebih baik
- kekurangan berpotensi menghilangkan keragaman populasi dan membuat current state terjebak pada solusi lokal
"""

def swap_rank(states, input_data, population_size):
    new_states = copy.deepcopy(states)
    max_swaps = max(1, len(states) // 2)
    num_swaps = random.randint(0, max_swaps-1)
    top_40_percent = max(1, population_size // 5 * 2)

    # urutkan new_state berdasarkan fitness
    new_states.sort(key=lambda x: x[1])

    for k in range (top_40_percent):
        for l in range(k+1, top_40_percent):
            selected_indexes = []
            new_state_a = copy.deepcopy(new_states[k])
            new_state_b = copy.deepcopy(new_states[l])

            for i in range(num_swaps):
                new_idx = random.randint(0, len(states) - 1)
                while new_idx in selected_indexes:
                    new_idx = random.randint(0, len(states) - 1)
                selected_indexes.append(new_idx)

            for i in range(len(new_state_a[0])):
                if i in selected_indexes:
                    temp = new_state_a[0][i]
                    new_state_a[0][i] = new_state_b[0][i]
                    new_state_b[0][i] = temp

            new_state_a = [new_state_a[0], fitness(new_state_a[0], input_data)]
            new_state_b = [new_state_b[0], fitness(new_state_b[0], input_data)]

            # append dengan menghindari dupilikasi
            if new_state_a not in new_states:
                new_states.append(new_state_a)
            if new_state_b not in new_states:
                new_states.append(new_state_b)

            # mutasi acak

            mutated_new_state_a = mutate(new_state_a[0], input_data)
            mutated_new_state_b = mutate(new_state_b[0], input_data)

            new_state_a = [mutated_new_state_a, fitness(mutated_new_state_a, input_data)]
            new_state_b = [mutated_new_state_b, fitness(mutated_new_state_b, input_data)]

            # append dengan menghindari dupilikasi
            if new_state_a not in new_states:
                new_states.append(new_state_a)
            if new_state_b not in new_states:
                new_states.append(new_state_b)

    new_states.sort(key=lambda x: x[1])
    new_states = new_states[:population_size]

    return new_states

"""
Genetic Swap Metode Roulette Wheel
- Melakukan penukaran maksimum 50% populasi
- melakukan penukaran secara acak untuk semua kandidat terpilih
- Melakukan penukaran pada level kode mata kuliah
- Kelebihan memiliki keragaman populasi yang lebih daripada metode rank
- Kekurangan memiliki kecepatan konvergensi yang lebih lambat
"""
def swap_roulette(states, input_data, population_size):

    # Menentukan Kandidat Parent
    max_parent_candidate = max(2, population_size // 2)
    # print("populasi maksimum parent candidate:", max_parent_candidate)

    # Membuat ruang roulette
    roullette_wheel = copy.deepcopy(states)

    # print("roullete wheel dibuat...")

    len_roullette_wheel = len(roullette_wheel)
    total_fitness = 0

    # print("menghitung total fitness...")

    for i in range(len_roullette_wheel):
        total_fitness += roullette_wheel[i][1]
    
    # print("total fitness:", total_fitness)
    
    # Semakin kecil fitness semakin besar peluang
    for i in range(len_roullette_wheel):
        roullette_wheel[i][1] = total_fitness - roullette_wheel[i][1]
    
    # print("menghitung peluang selesai")

    if total_fitness == 0:
        selected_parents = random.sample(roullette_wheel, max_parent_candidate)
    else:
        max_range_roullette = total_fitness * (len_roullette_wheel - 1)

        # memilih kandidat parent
        selected_parents = []
        for i in range(max_parent_candidate):
            selected = False
            while not selected:
                # print("max range:", max_range_roullette)
                pick = random.uniform(0, max_range_roullette)
                current = 0
                for j in range(len_roullette_wheel):
                    current += roullette_wheel[j][1]
                    if current >= pick:
                        if roullette_wheel[j] not in selected_parents:
                            selected_parents.append(states[j])
                            selected = True
                        break
    
    # print(f"{len(selected_parents)} kandidat parent terpilih...")
        
    # Melakukan swap pada parents
    new_states = copy.deepcopy(states)

    # urutkan new_state berdasarkan fitness
    for i in range(max_parent_candidate):
        for j in range(i+1, max_parent_candidate):
            selected_index = random.randint(0, len(states[i][0])-1)
            new_state_a = copy.deepcopy(selected_parents[i][0])
            new_state_b = copy.deepcopy(selected_parents[j][0])

            # tukar
            temp = new_state_a[selected_index]
            new_state_a[selected_index] = new_state_b[selected_index]
            new_state_b[selected_index] = temp

            new_state_a_set = [new_state_a, fitness(new_state_a, input_data)]
            new_state_b_set = [new_state_b, fitness(new_state_b, input_data)]

            # append dengan menghindari duplikasi
            if new_state_a_set not in new_states:
                new_states.append(new_state_a_set)
            if new_state_b_set not in new_states:
                new_states.append(new_state_b_set)

            # mutasi acak
            mutated_new_state_a = mutate(new_state_a, input_data)
            mutated_new_state_b = mutate(new_state_b, input_data)

            new_mutated_state_a_set = [mutated_new_state_a, fitness(mutated_new_state_a, input_data)]
            new_mutated_state_b_set = [mutated_new_state_b, fitness(mutated_new_state_b, input_data)]

            # append dengan menghindari duplikasi
            if new_mutated_state_a_set not in new_states:
                new_states.append(new_mutated_state_a_set)
            if new_mutated_state_b_set not in new_states:
                new_states.append(new_mutated_state_b_set)

    new_states.sort(key=lambda x: x[1])
    new_states = new_states[:population_size]

    return new_states

def genetic(input_data, population_size=50, iteration=100, method="rank"):
    print("\n=== Genetic Algorithm Module ===\n")
    time_start = time.time()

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
    states = []

    for x in range(population_size):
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

            state.append(copy.deepcopy(newData))
            newData.clear()

        states.append([state, fitness(state, input_data)])

    initial_state = copy.deepcopy(states)

    print(f"Melakukan swap {iteration}x...")
    fitness_history = []
    avg_fitness_history = []
    deviation_history = []
    states.sort(key=lambda x: x[1])
    fitness_history.append(states[0][1])

    initial_values = [state[1] for state in states]

    initial_sum = 0
    for val in initial_values:
        initial_sum += val

    avg_fitness_history.append(initial_sum / population_size)
    deviation_history.append(statistics.stdev(initial_values))

    for i in range(iteration):
        if method == "rank":
            states = swap_rank(states, input_data, population_size)
        elif method == "roulette":
            states = swap_roulette(states, input_data, population_size)
        else:
            print("Nilai method tidak valid, gunakan --help untuk more info, chill")
            break

        fitness_history.append(states[0][1])

        sum = 0
        all_values = []
        for j in range(population_size):
            sum += states[j][1]
            all_values.append(states[j][1])
        avg_fitness = sum / population_size
        avg_fitness_history.append(avg_fitness)

        # hitung deviase standar
        stdev = statistics.stdev(all_values)
        deviation_history.append(stdev)


    time_end = time.time()

    print("\n=== Genetic Algorithm Summary ===\n")
    print(f"Waktu eksekusi: {time_end - time_start} detik")

    # print initial population
    initial_state.sort(key=lambda x: x[1])
    print("\n=== Initial Population ===\n")
    df = pd.DataFrame(initial_state[0][0])
    print(df)
    print("\nInitial Fitness:", initial_state[0][1], "\n")
    print("Initial Fitness:", avg_fitness_history[0], "+/-", deviation_history[0], "\n")
    

    print("=== Hasil Akhir ===\n")
    df = pd.DataFrame(states[0][0])
    print(df)
    print("\nFitness akhir:", states[0][1], "\n")
    print("Fitness akhir:", avg_fitness_history[-1], "+/-", deviation_history[-1], "\n")

    # menyimpan data dalam excel untuk jadwal per ruangan kuliah
    # cek apakah ada folder output
    print("Menyimpan jadwal ke dalam folder output (cek timestamp terbaru)\n")
    if not os.path.exists("output"):
        os.makedirs("output")
    
    # buat folder pake timestamp
    timestamp = int(time.time())
    output_folder = f"output/jadwal_genetic_{timestamp}"
    os.makedirs(output_folder)

    # buat template jadwal ruangan dalam dataframe
    jadwal_ruangan = {}
    hari_kuliah = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat"]
    jam_perkuliahan = range(7, 18)

    for ruangan in input_data["ruangan"]:
        rows = []
        for jam in jam_perkuliahan:
            row = {"Waktu": jam}
            for hari in hari_kuliah:
                row[hari] = ""
            rows.append(row)
        jadwal_ruangan[ruangan["kode"]] = pd.DataFrame(rows, columns=["Waktu", *hari_kuliah])

        # ngemasukin jadwal, asumsi index 0 adalah hasil terbaik
        for i in range(len(states[0][0])):
            kelas = states[0][0][i]
            for j in range(len(kelas["waktu"])):
                hari = kelas["waktu"][j][0]
                jam_mulai = kelas["waktu"][j][1]
                durasi = kelas["durasi"][j]
                kode_mk = kelas["kode"]
                if kelas["ruangan"][j] == ruangan["kode"]:
                    for k in range(durasi):
                        jam = jam_mulai + k
                        jadwal_ruangan[ruangan["kode"]].loc[jadwal_ruangan[ruangan["kode"]]["Waktu"] == jam, hari] = kode_mk

        # simpan ke excel
        output_path = os.path.join(output_folder, f"jadwal_ruangan_{ruangan['kode']}.xlsx")
        jadwal_ruangan[ruangan["kode"]].to_excel(output_path, index=False)
        print(f"Jadwal ruangan {ruangan['kode']} disimpan di {output_path}")


    # Visualisasi fitness history
    plt.plot(avg_fitness_history, marker='o')
    plt.xlabel("Iterasi")
    plt.ylabel("Fitness")
    plt.title("Avg Fitness History (Less is better brok)")
    plt.gca().xaxis.set_major_locator(MaxNLocator(integer=True))
    plt.gca().yaxis.set_major_locator(MaxNLocator(integer=True))
    plt.show()

    return states[0][0], fitness_history