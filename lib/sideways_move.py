# Tubes-AI-1/lib/sideways_move.py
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

def sideways_move(input_data, maximum_sideways, neighbor_sample=100) : 
    # Inisialisasi: Catat waktu mulai, buat solusi acak, dan hitung cost awalnya.  
    print(f"Memulai sideways move") 
    print(f"Akan mengevaluasi {neighbor_sample} tetangga di setiap langkah.")
    waktu_mulai = time.perf_counter()
    solusi_awal = initial_state(input_data)
    solusi=copy.copy(solusi_awal)
    cost_function=[objective_function(input_data,solusi)]

    # Siapkan daftar pilihan untuk pembuatan tetangga agar lebih efisien.
    ruangan = [i['kode'] for i in input_data['ruangan']] 
    hari = ['senin', 'selasa', 'rabu', 'kamis', 'jumat']
    jam = list(range(7,18))
    # Inisialisasi penghitung iterasi perubahan jadwal dan berapa banyak sideways dilakukan.
    sideways_change=0
    iterasi=0
    while True :
        # Variabel untuk melacak tetangga terbaik yang ditemukan setiap langkah.
        tetangga_terbaik_lokal = None
        cost_terbaik_lokal = cost_function[-1] 
        # Proses Sampling: Hasilkan dan evaluasi 'neighbor_sample' tetangga
        for _ in range(neighbor_sample):
            calon_tetangga = random_neighbor(solusi, input_data, hari, jam, ruangan)
            cost_calon = objective_function(input_data, calon_tetangga)
            
            # Simpan jika diperoleh calon yang lebih baik atau sama
            if cost_calon <= cost_terbaik_lokal:
                cost_terbaik_lokal = cost_calon
                tetangga_terbaik_lokal = calon_tetangga

        # Keputusan: Penentuan arah perpindahan/pertukaran setelah mengevaluasi semua sampel.
        if tetangga_terbaik_lokal and cost_terbaik_lokal <= cost_function[-1]:
            # Pertambahan perhitungan jika terdapat gerakan menyamping
            if cost_terbaik_lokal==cost_function[-1] :
                sideways_change+=1
                print(f"Langkah {iterasi+ 1}: Melakukan sideways move ({sideways_change}/{maximum_sideways}). Cost tetap: {cost_terbaik_lokal}")
            else : 
                sideways_change=0
                print(f"Langkah {iterasi+1}: Ditemukan tetangga lebih baik. Cost baru: {cost_terbaik_lokal}")
            # Perbarui solusi jika ditemukan tetangga yang lebih baik
            solusi = copy.deepcopy(tetangga_terbaik_lokal)
            cost_function.append(cost_terbaik_lokal)
            iterasi += 1
        else:
            # Terjebak di optimum lokal jika tidak ada tetangga yang lebih baik.
            print("\nTidak ada tetangga lebih baik yang ditemukan. Terjebak di optimum lokal.")
            break
        # Kondisi berhenti jika optimum global tercapai
        if cost_function[-1] == 0:
            print("\noptimum global (cost=0) ditemukan.")
            break
        # Kondisi berhenti jika telah melakukan gerakan menyamping melebihi batas
        if sideways_change >= maximum_sideways:
            print(f"\nBatas maksimum sideways move ({maximum_sideways}) tercapai. Menghentikan pencarian.")
            break
    # perhitungan durasi eksekusi
    waktu_selesai = time.perf_counter()
    durasi = waktu_selesai-waktu_mulai
    # output yang menampilkan ringkasan hasil
    print('solusi awal : ')
    display_schedule(solusi_awal,input_data)
    print('cost awal :', cost_function[0] )
    print('\nsolusi akhir :')
    display_schedule(solusi, input_data)
    print('cost akhir :', cost_function[-1], "\n")
    print(f"Jumlah langkah perbaikan: {iterasi}")
    print(f"Durasi eksekusi: {durasi:.4f} detik")
    return solusi, cost_function, iterasi, durasi

        
    