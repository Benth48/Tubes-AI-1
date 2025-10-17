import random
import time
import matplotlib.pyplot as plt
import pandas as pd
import os

HARI = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat"]
JAM = list(range(7, 18))

def buat_initial_state(kelas_mk, ruangan):
    jadwal = {}
    list_ruangan = list(ruangan.keys())
    
    slot_waktu_ruang = []
    for hari in HARI:
        for jam in JAM:
            for ruang in list_ruangan:
                slot_waktu_ruang.append((hari, jam, ruang))
    
    random.shuffle(slot_waktu_ruang)
    
    slot_idx = 0
    for kode_mk, detail in kelas_mk.items():
        for _ in range(detail["sks"]):
            if slot_idx < len(slot_waktu_ruang):
                slot = slot_waktu_ruang[slot_idx]
                jadwal[slot] = kode_mk
                slot_idx += 1
    
    return jadwal

def hitung_cost(jadwal, kelas_mk, ruangan, mahasiswa):
    total_cost = 0
    
    # Aturan 1: Bentrok jadwal mahasiswa
    cost_mahasiswa = 0
    mahasiswa_jadwal = {}
    for (hari, jam, _), kode_mk in jadwal.items():
        for nim, detail in mahasiswa.items():
            if kode_mk in detail["daftar_mk"]:
                if nim not in mahasiswa_jadwal:
                    mahasiswa_jadwal[nim] = []
                mahasiswa_jadwal[nim].append((hari, jam))
    
    for nim, jadwal_mhs in mahasiswa_jadwal.items():
        bentrok = len(jadwal_mhs) - len(set(jadwal_mhs))
        cost_mahasiswa += bentrok
    total_cost += cost_mahasiswa
    
    # Aturan 3: Selisih kuota ruangan
    cost_kuota = 0
    for (hari, jam, ruang), kode_mk in jadwal.items():
        mahasiswa_di_kelas = kelas_mk[kode_mk]["jumlah_mahasiswa"]
        kuota_ruangan = ruangan[ruang]["kuota"]
        if mahasiswa_di_kelas > kuota_ruangan:
            selisih = mahasiswa_di_kelas - kuota_ruangan
            cost_kuota += selisih
            
    total_cost += cost_kuota
    return total_cost

def dapatkan_neighbor(jadwal, ruangan):
    neighbor = jadwal.copy()
    langkah = random.choice(["tukar", "pindah"])
    keys = list(neighbor.keys())

    if len(keys) < 2: return neighbor

    if langkah == "tukar":
        key1, key2 = random.sample(keys, 2)
        neighbor[key1], neighbor[key2] = neighbor[key2], neighbor[key1]
    elif langkah == "pindah":
        key_terisi = random.choice(keys)
        slot_kosong = None
        list_ruangan = list(ruangan.keys())
        while True:
            hari = random.choice(HARI)
            jam = random.choice(JAM)
            ruang = random.choice(list_ruangan)
            if (hari, jam, ruang) not in neighbor:
                slot_kosong = (hari, jam, ruang)
                break
        if slot_kosong:
            neighbor[slot_kosong] = neighbor.pop(key_terisi)
    return neighbor

def format_jadwal(jadwal, data_mk):
    if not jadwal:
        return []

    jadwal_per_mk = {}
    for (hari, jam, ruang), kode_mk in jadwal.items():
        if kode_mk not in jadwal_per_mk:
            jadwal_per_mk[kode_mk] = []
        jadwal_per_mk[kode_mk].append({'hari': hari, 'jam': jam, 'ruang': ruang})

    tabel_data = []
    for kode_mk, slots in jadwal_per_mk.items():
        per_hari_ruang = {}
        for slot in slots:
            key = (slot['hari'], slot['ruang'])
            if key not in per_hari_ruang:
                per_hari_ruang[key] = []
            per_hari_ruang[key].append(slot['jam'])

        for (hari, ruang), list_jam in per_hari_ruang.items():
            list_jam.sort()
            if not list_jam: continue

            jam_mulai = list_jam[0]
            durasi = 1
            for i in range(1, len(list_jam)):
                if list_jam[i] == list_jam[i-1] + 1:
                    durasi += 1
                else:
                    tabel_data.append({
                        "Kode Mata Kuliah": kode_mk, "Jumlah Mahasiswa": data_mk[kode_mk]['jumlah_mahasiswa'],
                        "Ruangan": ruang, "Waktu": f"{hari}, Jam {jam_mulai}:00", "Durasi (jam)": durasi
                    })
                    jam_mulai = list_jam[i]
                    durasi = 1
            tabel_data.append({
                "Kode Mata Kuliah": kode_mk, "Jumlah Mahasiswa": data_mk[kode_mk]['jumlah_mahasiswa'],
                "Ruangan": ruang, "Waktu": f"{hari}, Jam {jam_mulai}:00", "Durasi (jam)": durasi
            })
    
    tabel_data.sort(key=lambda x: (x['Kode Mata Kuliah'], x['Waktu']))

    tabel_data = pd.DataFrame(tabel_data)
    grouped_tabel_data = tabel_data.groupby('Kode Mata Kuliah').agg({
    'Jumlah Mahasiswa': 'first' ,
    'Ruangan': lambda x: ', '.join(x.astype(str)), 
    'Durasi (jam)': lambda x: ', '.join(x.astype(str))
    })
    return grouped_tabel_data

def simpan_jadwal_per_ruangan_excel(jadwal, list_hari, list_jam):
    if not jadwal:
        print("Jadwal kosong, tidak ada file yang dibuat.")
        return

    data_list = []
    for (hari, jam, ruang), mk in jadwal.items():
        data_list.append({"Hari": hari, "Jam": jam, "Ruangan": ruang, "MK": mk})
    
    df_flat = pd.DataFrame(data_list)
    
    ruangan_unik = df_flat['Ruangan'].unique()
    
    if not os.path.exists("output"):
        os.makedirs("output")
    
    output_folder = f"output/jadwal_stochastic_{int(time.time())}"
    os.makedirs(output_folder)

    for ruang in ruangan_unik:
        df_ruang = df_flat[df_flat['Ruangan'] == ruang]
        
        jadwal_pivoted = df_ruang.pivot_table(
            index='Jam', 
            columns='Hari', 
            values='MK', 
            aggfunc='first'
        )
        
        jadwal_pivoted = jadwal_pivoted.reindex(index=list_jam, columns=list_hari)
        
        jadwal_pivoted.fillna('', inplace=True)

        output_path = os.path.join(output_folder, f"jadwal_ruangan_{ruang}.xlsx")
        jadwal_pivoted.to_excel(output_path)

def stochastic_hill_climbing(input_data, max_iterations=5000):
    list_objective = []
        
    kelas_mk_dict = {kelas_mk["kode"] : {"jumlah_mahasiswa" : kelas_mk["jumlah_mahasiswa"], "sks" : kelas_mk["sks"]} for kelas_mk in input_data["kelas_mata_kuliah"]}
    ruangan_dict = {ruangan["kode"] : {"kuota" : ruangan["kuota"]} for ruangan in input_data["ruangan"]}
    mahasiswa_dict = {mahasiswa["nim"] : {"daftar_mk" : mahasiswa["daftar_mk"], "prioritas" : mahasiswa["prioritas"]} for mahasiswa in input_data["mahasiswa"]}

    waktu_mulai = time.perf_counter()

    solusi_awal = buat_initial_state(kelas_mk_dict, ruangan_dict)
    solusi_sekarang = solusi_awal.copy()
    cost_sekarang = hitung_cost(solusi_sekarang, kelas_mk_dict, ruangan_dict, mahasiswa_dict)
    
    for i in range(max_iterations):
        neighbor = dapatkan_neighbor(solusi_sekarang, ruangan_dict)
        cost_neighbor = hitung_cost(neighbor, kelas_mk_dict, ruangan_dict, mahasiswa_dict)
        
        if cost_neighbor < cost_sekarang:
            solusi_sekarang = neighbor
            cost_sekarang = cost_neighbor

            if cost_sekarang == 0:
                break
        
        list_objective.append(cost_sekarang)
    
    waktu_selesai = time.perf_counter()
    durasi = waktu_selesai - waktu_mulai

    print(f"State Awal :")
    print(format_jadwal(solusi_awal, kelas_mk_dict))
    print()
    
    print(f"State Akhir :")
    print(format_jadwal(solusi_sekarang, kelas_mk_dict))
    print()

    cost_awal = hitung_cost(solusi_awal, kelas_mk_dict, ruangan_dict, mahasiswa_dict)
    print(f"Nilai objective function awal: {cost_awal}")
    print(f"Nilai objective function akhir : {cost_sekarang}")
    print(f"Banyak iterasi hingga proses pencarian berhenti : {i}")
    print(f"Durai Proses Pencarian : {durasi:.4f} detik")

    simpan_jadwal_per_ruangan_excel(solusi_sekarang, HARI, JAM)
            
    return solusi_sekarang, list_objective
