import random
import math
import json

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
        return neighbor # Tidak bisa melakukan apa-apa jika jadwal terlalu sedikit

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
    
    temperatur_awal = 1000.0
    temperatur_akhir = 0.1
    cooling_rate = 0.995
    
    temperatur_sekarang = temperatur_awal

    kelas_mk_dict = {kelas_mk["kode"] : {"jumlah_mahasiswa" : kelas_mk["jumlah_mahasiswa"], "sks" : kelas_mk["sks"]} for kelas_mk in input_data["kelas_mata_kuliah"]}
    ruangan_dict = {ruangan["kode"] : {"kuota" : ruangan["kuota"]} for ruangan in input_data["ruangan"]}
    mahasiswa_dict = {mahasiswa["nim"] : {"daftar_mk" : mahasiswa["daftar_mk"], "prioritas" : mahasiswa["prioritas"]} for mahasiswa in input_data["mahasiswa"]}
    
    solusi_sekarang = buat_initial_state(kelas_mk_dict, ruangan_dict)
    cost_sekarang = hitung_cost(solusi_sekarang, kelas_mk_dict, ruangan_dict, mahasiswa_dict)
    
    solusi_terbaik = solusi_sekarang
    cost_terbaik = cost_sekarang
    
    iterasi = 0
    
    print(f"Initial State Cost: {cost_sekarang}")

    while temperatur_sekarang > temperatur_akhir:
        neighbor = dapatkan_neighbor(solusi_sekarang, ruangan_dict)
        cost_neighbor = hitung_cost(neighbor, kelas_mk_dict, ruangan_dict, mahasiswa_dict)
        
        delta_cost = cost_neighbor - cost_sekarang
        
        if delta_cost < 0:
            solusi_sekarang = neighbor
            cost_sekarang = cost_neighbor
        else:
            probabilitas_penerimaan = math.exp(-delta_cost / temperatur_sekarang)
            if random.random() < probabilitas_penerimaan:
                solusi_sekarang = neighbor
                cost_sekarang = cost_neighbor
        
        if cost_sekarang < cost_terbaik:
            solusi_terbaik = solusi_sekarang
            cost_terbaik = cost_sekarang
        
        temperatur_sekarang *= cooling_rate
        
        iterasi += 1
        if iterasi % 100 == 0:
            print(f"Iterasi {iterasi}: Temp={temperatur_sekarang:.2f}, Cost Saat Ini={cost_sekarang}, Cost Terbaik={cost_terbaik}")
    print(solusi_terbaik)
    return solusi_terbaik, cost_terbaik