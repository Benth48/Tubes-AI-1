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

def tampilkan_jadwal_dalam_tabel(jadwal, data_mk):
    if not jadwal:
        print("Jadwal kosong.")
        return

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
                        "kode_mk": kode_mk, "mahasiswa": data_mk[kode_mk]['jumlah_mahasiswa'],
                        "ruangan": ruang, "waktu": f"{hari}, Jam {jam_mulai}:00", "durasi": f"{durasi} jam"
                    })
                    jam_mulai = list_jam[i]
                    durasi = 1
            tabel_data.append({
                "kode_mk": kode_mk, "mahasiswa": data_mk[kode_mk]['jumlah_mahasiswa'],
                "ruangan": ruang, "waktu": f"{hari}, Jam {jam_mulai}:00", "durasi": f"{durasi} jam"
            })
    
    tabel_data.sort(key=lambda x: (x['kode_mk'], x['waktu']))

    lebar_mk = max(len("Kode Mata Kuliah"), max(len(row['kode_mk']) for row in tabel_data))
    lebar_mhs = max(len("Jml Mahasiswa"), max(len(str(row['mahasiswa'])) for row in tabel_data))
    lebar_ruang = max(len("Ruangan"), max(len(row['ruangan']) for row in tabel_data))
    lebar_waktu = max(len("Waktu"), max(len(row['waktu']) for row in tabel_data))
    lebar_durasi = max(len("Durasi"), max(len(row['durasi']) for row in tabel_data))

    header = (f"| {'Kode Mata Kuliah'.ljust(lebar_mk)} "
              f"| {'Jml Mahasiswa'.ljust(lebar_mhs)} "
              f"| {'Ruangan'.ljust(lebar_ruang)} "
              f"| {'Waktu'.ljust(lebar_waktu)} "
              f"| {'Durasi'.ljust(lebar_durasi)} |")
    pemisah = "-" * len(header)
    
    print(pemisah)
    print(header)
    print(pemisah)

    mk_tercetak = set()
    for row in tabel_data:
        kode_mk_str = row['kode_mk']
        mahasiswa_str = str(row['mahasiswa'])
        
        if row['kode_mk'] not in mk_tercetak:
            baris_data = (f"| {kode_mk_str.ljust(lebar_mk)} "
                          f"| {mahasiswa_str.ljust(lebar_mhs)} "
                          f"| {row['ruangan'].ljust(lebar_ruang)} "
                          f"| {row['waktu'].ljust(lebar_waktu)} "
                          f"| {row['durasi'].ljust(lebar_durasi)} |")
            mk_tercetak.add(row['kode_mk'])
        else:
            baris_data = (f"| {''.ljust(lebar_mk)} "
                          f"| {''.ljust(lebar_mhs)} "
                          f"| {row['ruangan'].ljust(lebar_ruang)} "
                          f"| {row['waktu'].ljust(lebar_waktu)} "
                          f"| {row['durasi'].ljust(lebar_durasi)} |")
        print(baris_data)
        if tabel_data.index(row) < len(tabel_data) - 1 and tabel_data[tabel_data.index(row) + 1]['kode_mk'] != row['kode_mk']:
             print(pemisah)

    if tabel_data:
        print(pemisah)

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
    
    solusi_sekarang = buat_initial_state(kelas_mk_dict, ruangan_dict)
    cost_sekarang = hitung_cost(solusi_sekarang, kelas_mk_dict, ruangan_dict, mahasiswa_dict)

    print(f"State Awal :")
    tampilkan_jadwal_dalam_tabel(solusi_sekarang, kelas_mk_dict)
    print(f"Nilai objective function awal: {cost_sekarang}")
    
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

    print(f"State Akhir : ")
    tampilkan_jadwal_dalam_tabel(solusi_terbaik, kelas_mk_dict)
    print(f"Nilai objective function akhir: {cost_terbaik}")
    print(f"Durai Proses Pencarian : {durasi:.4f} detik")
    print(f"Nilai objective function akhir yang dicapai : {cost_terbaik}")

    print(f"Frekuensi stuck di local optima : {stuck_frequency_counter}")
    list_iterasi = [i for i in range(len(list_objective))]
    plt.figure(figsize=(12, 6))
    plt.plot(list_iterasi, list_probabilitas)
    plt.title('Probabilitas Penerimaan vs. Iterasi', fontsize=16)
    plt.xlabel('Iterasi', fontsize=12)
    plt.ylabel('Probabilitas', fontsize=12)
    plt.grid(True)
    plt.ylim(0, 1)
    plt.show()

    plt.figure(figsize=(12, 6))
    plt.plot(list_iterasi, list_objective)
    plt.title('Objective Function vs. Iterasi', fontsize=16)
    plt.xlabel('Iterasi', fontsize=12)
    plt.ylabel('Objective Function', fontsize=12)
    plt.grid(True)
    plt.show()

    return solusi_terbaik, cost_terbaik, list_objective, list_probabilitas, stuck_frequency_counter