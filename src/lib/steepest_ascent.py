# Tubes-AI-1/lib/steepest_ascent.py
import copy
import random
from .utils import initial_state, objective_function, display_schedule
import time

# fungsi pemilihan tetangga
def random_neighbor(solusi, input_data, hari, jam, ruangan):

    neighbor = copy.deepcopy(solusi)
    # Pilih satu slot acak dari jadwal yang ada untuk diubah
    slot_ubah = random.choice(list(neighbor.keys()))
    
    # Hasilkan slot tujuan yang baru dan acak
    hari_acak = random.choice(hari)
    jam_acak = random.choice(jam)
    ruangan_acak = random.choice(ruangan)
    slot_tujuan = (hari_acak, jam_acak, ruangan_acak)

    if slot_tujuan not in neighbor:
        # Move: Pindahkan jadwal ke slot kosong
        neighbor[slot_tujuan] = neighbor.pop(slot_ubah)
    else:
        # Swap: Tukar dengan jadwal yang sudah ada di slot tujuan
        neighbor[slot_ubah], neighbor[slot_tujuan] = neighbor[slot_tujuan], neighbor[slot_ubah]
        
    return neighbor

# fungsi steepest ascent hill climbing
def steepest_ascent(input_data, silent, neighbor_sample=100): 
    # Inisialisasi: Catat waktu mulai, buat solusi acak, dan hitung cost awalnya.
    waktu_mulai = time.perf_counter()
    solusi_awal = initial_state(input_data)
    solusi = copy.copy(solusi_awal)
    cost_function = [objective_function(input_data, solusi)]

    # Siapkan daftar pilihan untuk pembuatan tetangga agar lebih efisien.
    ruangan = [i['kode'] for i in input_data['ruangan']] 
    hari = ['senin', 'selasa', 'rabu', 'kamis', 'jumat']
    jam = list(range(7, 18))
    # Inisialisasi penghitung iterasi perubahan jadwal.
    iterasi = 0
    if not silent:
        print(f"Memulai Steepest Ascent. Cost awal: {cost_function[0]}")
        print(f"Akan mengevaluasi {neighbor_sample} tetangga di setiap langkah.")
    # Loop pencarian, akan berhenti jika mencapai optimum lokal.
    while True:
        # Variabel untuk melacak tetangga terbaik yang ditemukan setiap langkah.
        tetangga_terbaik_lokal = None
        cost_terbaik_lokal = cost_function[-1] 
        # Proses Sampling: Hasilkan dan evaluasi 'neighbor_sample' tetangga
        for _ in range(neighbor_sample):
            calon_tetangga = random_neighbor(solusi, input_data, hari, jam, ruangan)
            cost_calon = objective_function(input_data, calon_tetangga)
            
            # Simpan jika diperoleh calon yang lebih baik
            if cost_calon < cost_terbaik_lokal:
                cost_terbaik_lokal = cost_calon
                tetangga_terbaik_lokal = calon_tetangga
        
        # Keputusan: Penentuan arah perpindahan/pertukaran setelah mengevaluasi semua sampel.
        if tetangga_terbaik_lokal and cost_terbaik_lokal < cost_function[-1]:
            # Perbarui solusi jika ditemukan tetangga yang lebih baik
            solusi = copy.deepcopy(tetangga_terbaik_lokal)
            cost_function.append(cost_terbaik_lokal)
            iterasi += 1
            if not silent:
                print(f"Langkah {iterasi}: Ditemukan tetangga lebih baik. Cost baru: {cost_function[-1]}")
        else:
            # Terjebak di optimum lokal jika tidak ada tetangga yang lebih baik.
            if not silent:
                print("\nTidak ada tetangga lebih baik yang ditemukan. Terjebak di optimum lokal.")
            break
            
        # Kondisi berhenti jika optimum global tercapai
        if cost_function[-1] == 0:
            if not silent:
                print("\noptimum global (cost=0) ditemukan.")
            break
    # perhitungan durasi eksekusi
    waktu_selesai = time.perf_counter()
    durasi = waktu_selesai - waktu_mulai
    
    # output yang menampilkan ringkasan hasil
    if not silent:
        print("\n--- HASIL STEEPEST ASCENT ---")
        print('Solusi Awal:')
        display_schedule(solusi_awal, input_data)
        print('Cost Awal:', cost_function[0])
        print('\nSolusi Akhir:')
        display_schedule(solusi, input_data)
        print('Cost Akhir:', cost_function[-1])
        print(f"Jumlah langkah perbaikan: {iterasi}")
        print(f"Durasi eksekusi: {durasi:.4f} detik")
        
    return solusi, cost_function, iterasi, durasi
        
    