import random
import math
import matplotlib.pyplot as plt
import time

HARI = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat"]
JAM = list(range(7, 18)) 

BOBOT_PRIORITAS = {1: 1.75, 2: 1.5, 3: 1.25} 


def buat_initial_state(kelas_mk, ruangan):
    """Membuat jadwal awal secara acak (initial state)."""
    jadwal = {}
    list_ruangan = list(ruangan.keys())
    
    # Buat daftar semua slot waktu yang mungkin (1 jam per slot)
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
    """Menghitung total biaya (penalti) dari sebuah jadwal."""
    total_cost = 0
    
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
    """Menghasilkan jadwal baru dengan melakukan satu perubahan acak."""
    neighbor = jadwal.copy()
    
    langkah = random.choice(["tukar", "pindah"])
    
    keys = list(neighbor.keys())
    if len(keys) < 2:
        return neighbor 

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

def simulated_annealing(input_data):
    """Menjalankan algoritma Simulated Annealing untuk mencari jadwal optimal."""
    list_probabilitas = []
    list_iterasi = []
    list_objective = []

    waktu_mulai = time.perf_counter()

    temperatur_awal = 100
    temperatur_akhir = 0.1
    cooling_rate = 0.99
    
    temperatur_sekarang = temperatur_awal

    kelas_mk_dict = {kelas_mk["kode"] : {"jumlah_mahasiswa" : kelas_mk["jumlah_mahasiswa"], "sks" : kelas_mk["sks"]} for kelas_mk in input_data["kelas_mata_kuliah"]}
    ruangan_dict = {ruangan["kode"] : {"kuota" : ruangan["kuota"]} for ruangan in input_data["ruangan"]}
    mahasiswa_dict = {mahasiswa["nim"] : {"daftar_mk" : mahasiswa["daftar_mk"], "prioritas" : mahasiswa["prioritas"]} for mahasiswa in input_data["mahasiswa"]}
    
    solusi_awal = buat_initial_state(kelas_mk_dict, ruangan_dict)
    solusi_sekarang = solusi_awal.copy()
    cost_sekarang = hitung_cost(solusi_sekarang, kelas_mk_dict, ruangan_dict, mahasiswa_dict)
    
    solusi_terbaik = solusi_sekarang
    cost_terbaik = cost_sekarang

    stuck_threshold = 50
    stuck_frequency_counter = 0
    iterations_since_last_improvement = 0
    is_currently_stuck = False
    
    iterasi = 0
    
    while temperatur_sekarang > temperatur_akhir:
        iterasi += 1

        list_iterasi.append(iterasi)

        neighbor = dapatkan_neighbor(solusi_sekarang, ruangan_dict)
        cost_neighbor = hitung_cost(neighbor, kelas_mk_dict, ruangan_dict, mahasiswa_dict)
        
        delta_cost = cost_neighbor - cost_sekarang
        
        if delta_cost < 0:
            solusi_sekarang = neighbor
            cost_sekarang = cost_neighbor
            list_probabilitas.append(1)
        else:
            probabilitas_penerimaan = math.exp(-delta_cost / temperatur_sekarang)
            if random.random() < probabilitas_penerimaan:
                solusi_sekarang = neighbor
                cost_sekarang = cost_neighbor
            list_probabilitas.append(probabilitas_penerimaan)
        
        if cost_sekarang < cost_terbaik:
            # Ditemukan solusi global yang lebih baik
            solusi_terbaik = solusi_sekarang
            cost_terbaik = cost_sekarang
            
            # Reset pelacak
            iterations_since_last_improvement = 0
            is_currently_stuck = False
        else:
            # Tidak ada perbaikan pada solusi terbaik di iterasi ini
            iterations_since_last_improvement += 1
        
        list_objective.append(cost_terbaik)
        
        if iterations_since_last_improvement > stuck_threshold and not is_currently_stuck:
            stuck_frequency_counter += 1
            is_currently_stuck = True # Tandai bahwa kita sedang dalam kondisi stuck
        
        temperatur_sekarang *= cooling_rate

    waktu_selesai = time.perf_counter()
    durasi = waktu_selesai - waktu_mulai

    print(f"State Awal :")
    cost_awal = hitung_cost(solusi_awal, kelas_mk_dict, ruangan_dict, mahasiswa_dict)
    print(f"Nilai objective function awal: {cost_awal}")

    print(f"Nilai objective function akhir: {cost_terbaik}")
    print(f"Durai Proses Pencarian : {durasi:.4f} detik")
    print(f"Nilai objective function akhir yang dicapai : {cost_terbaik}")

    print(f"Frekuensi stuck di local optima : {stuck_frequency_counter}")
    list_iterasi = [i for i in range(len(list_objective))]
    plt.figure(figsize=(12, 6))
    plt.plot(list_probabilitas, linestyle='-', markersize=4)
    plt.title('Probabilitas Penerimaan vs. Iterasi', fontsize=16)
    plt.xlabel('Iterasi', fontsize=12)
    plt.ylabel('Probabilitas', fontsize=12)
    plt.grid(True)
    plt.ylim(0, 1)
    plt.show()

    return solusi_terbaik, list_objective