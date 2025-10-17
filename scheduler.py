"""
====================================================
Tugas Besar IF3170 - Artificial Intelligence
====================================================

Anggota Kelompok:
    1. 13222033 - Anas Fathurrahman
    2. 
    3. 

Deskripsi:
    Modul utama untuk menjalankan algoritma local search untuk
    penjadwalan mata kuliah di ITB.


"""

# Import Modules

import json
import argparse

# Modul Genetic Algorithm
from lib.genetic import genetic
from lib.steepest_ascent import steepest_ascent
from lib.sideways_move import sideways_move
from lib.random_restart import random_restart
from lib.simulated_annealing import simulated_annealing
from lib.stochastic import stochastic_hill_climbing
from lib.utils import *

import matplotlib.pyplot as plt
# File Loader
def load_input(file_path):
    with open(file_path, 'r') as file:
        data = json.load(file)
    return data

#fungsi visualisasi hasil
def display_schedule(solution, input_data):
    """
    Memformat dan mencetak jadwal akhir dengan format tabel yang rapi.
    """
    # Buat struktur data yang lebih mudah untuk ditampilkan, dikelompokkan per mata kuliah
    schedule_by_mk = {}
    mk_info = {mk['kode']: mk for mk in input_data['kelas_mata_kuliah']}

    for slot, mk_kode in solution.items():
        if mk_kode not in schedule_by_mk:
            schedule_by_mk[mk_kode] = {
                "jumlah_mahasiswa": mk_info[mk_kode]['jumlah_mahasiswa'],
                "sks": mk_info[mk_kode]['sks'],
                "waktu": [],
                "ruangan": []
            }
        
        hari, jam, ruangan = slot
        schedule_by_mk[mk_kode]['waktu'].append(f"[{hari.capitalize()}, {jam}]")
        schedule_by_mk[mk_kode]['ruangan'].append(ruangan)

    # Cetak header tabel
    print("\n" + "="*80)
    print("HASIL PENJADWALAN AKHIR")
    print("="*80)
    print(f"{'#':<3} {'KODE':<12} {'JML MHS':<8} {'RUANGAN':<25} {'WAKTU':<30}")
    print(f"-"*80)

    # Cetak setiap baris jadwal
    for i, (mk_kode, data) in enumerate(sorted(schedule_by_mk.items())):
        # Menggabungkan list ruangan dan waktu menjadi string yang rapi
        ruangan_str = ', '.join(sorted(list(set(data['ruangan']))))
        waktu_str = ', '.join(sorted(data['waktu']))
        
        print(f"{i+1:<3} {mk_kode:<12} {data['jumlah_mahasiswa']:<8} {ruangan_str:<25} {waktu_str:<30}")
    print("="*80)

def plot_cost_history(cost_history, algorithm_name):
    """
    Menampilkan plot dari riwayat nilai cost function terhadap iterasi/langkah perbaikan.
    """
    plt.figure(figsize=(10, 6))
    plt.plot(cost_history, marker='o', linestyle='-', markersize=4)
    plt.title(f'Konvergensi Cost Function - Algoritma {algorithm_name}')
    plt.xlabel('Langkah Perbaikan (Improvement Step)')
    plt.ylabel('Nilai Konflik (Cost)')
    plt.grid(True)
    plt.tight_layout()
    print("\nMenampilkan plot konvergensi. Tutup window plot untuk mengakhiri program.")
    plt.show()

def main():

    # Parsing Argumen
    parser = argparse.ArgumentParser(description='Modul penjadwalan kuliah - Tugas Besar IF3170 : Artificial Intelligence')
    parser.add_argument('input_file', type=str, help='Path ke file input JSON')
    parser.add_argument('algoritma', type=str, choices=['steepest_ascent', 'genetic', 'sideways_move', 'random_restart', 'stochastic', 'simulated_annealing'], help='Algoritma yang digunakan')

    # Argumen untuk sideways move algorithm
    parser.add_argument('--sideways', type=int, default=50, help='Jumlah maksimum sideways yang dilakukan')
    
    # Argumen untuk random restart algorithm
    parser.add_argument('--restarts', type=int, default=10, help='Jumlah restart yang akan dilakukan (RRHC)')

    # Argumen untuk stochastic hill climbing
    parser.add_argument('--max_iter', type=int, default=5000, help='Iterasi maksimal')

    # Argumen untuk genetic algorithm
    parser.add_argument('--population', type=int, default=50, help='Ukuran populasi, default 50')
    parser.add_argument('--iteration', type=int, default=100, help='Jumlah iterasi, default 100')
    parser.add_argument('--method', type=str, default='rank', choices=['rank', 'roulette'], help='Metode seleksi, default rank')


    args = parser.parse_args()

    # Memanggil file loader
    input_data = load_input(args.input_file)
    print("Input data berhasil dimuat.")

    # Memanggil Algoritma

    """
    Daftar Algoritma:
    1. Genetic Algorithm
    2. Hill Climbing
    3. Simulated Annealing
    """
    # Variabel untuk menampung hasil
    final_solution = None
    cost_history = None
    
    # Memanggil Algoritma
    if args.algoritma == "genetic":
        # Pastikan fungsi genetic Anda mengembalikan (solusi_akhir, riwayat_cost)
        final_solution, cost_history = genetic(input_data, args.population, args.iteration, args.method)
    
    elif args.algoritma == 'steepest_ascent':
        # Pastikan fungsi steepest_ascent mengembalikan (solusi, riwayat_cost, total_iterasi)
        final_solution, cost_history, _ = steepest_ascent(input_data)
    
    elif args.algoritma == 'sideways_move':
        # Pastikan fungsi sideways_move mengembalikan (solusi, riwayat_cost, total_iterasi)
        final_solution, cost_history, _ = sideways_move(input_data, maximum_sideways=args.sideways)
    
    elif args.algoritma == 'random_restart':
        # Pastikan fungsi random_restart mengembalikan (solusi_terbaik, cost_terbaik, riwayat_cost_global)
        final_solution, cost_history, _ = random_restart(input_data, max_restarts=args.restarts)
    
    elif args.algoritma == "simulated_annealing":
        final_solution, cost_history = simulated_annealing(input_data)

    elif args.algoritma == "stochastic":
        final_solution, cost_history = stochastic_hill_climbing(input_data, max_iterations=args.max_iter)

    # Setelah algoritma berjalan, tampilkan output dan plot jika hasilnya ada
    if final_solution and cost_history:
        display_schedule(final_solution, input_data)
        plot_cost_history(cost_history, args.algoritma.replace('_', ' ').title())
    else:
        print("Eksekusi algoritma tidak menghasilkan solusi.")

if __name__ == "__main__":
    main()