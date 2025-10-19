"""
====================================================
Tugas Besar IF3170 - Artificial Intelligence
====================================================

Anggota Kelompok:
    1. 13222033 - Anas Fathurrahman
    2. 10122043 - Beni Lesmana
    3. 10122074 - Muhammad Zakkiy

Deskripsi:
    Modul utama untuk menjalankan algoritma local search untuk
    penjadwalan mata kuliah di ITB.
"""

# Import Modules

import json
import argparse
import os
import time
import pandas as pd

# Modul Genetic Algorithm
from lib.genetic import genetic
from lib.steepest_ascent import steepest_ascent
from lib.sideways_move import sideways_move
from lib.random_restart import random_restart
from lib.simulated_annealing import simulated_annealing
from lib.stochastic import stochastic_hill_climbing
from lib.utils import *


# File Loader
def load_input(file_path):
    with open(file_path, 'r') as file:
        data = json.load(file)
    return data



def main():

    # Parsing Argumen
    parser = argparse.ArgumentParser(description='Modul penjadwalan kuliah - Tugas Besar IF3170 : Artificial Intelligence')
    parser.add_argument('input_file', type=str, help='Path ke file input JSON')
   
    parser.add_argument('algoritma', type=str, choices=['steepest_ascent', 'genetic', 'sideways_move', 'random_restart', 'stochastic', 'simulated_annealing'], help='Algoritma yang digunakan')
    
    # Argumen untuk steepest ascent algorithm
    parser.add_argument( '--silent', action='store_true', help='Jalankan dalam mode senyap (tanpa print/plot)')
    
    # Argumen untuk sideways move algorithm
    parser.add_argument('--sideways', type=int, default=50, help='Jumlah maksimum sideways yang dilakukan')
    
    # Argumen untuk random restart algorithm
    parser.add_argument('--restarts', type=int, default=10, help='Jumlah restart yang akan dilakukan (RRHC)')

    # Argumen untuk stochastic hill climbing
    parser.add_argument('--max_iter', type=int, default=5000, help='Iterasi maksimal')

    # Argumen untuk stochastic hill climbing
    parser.add_argument('--initial_temperature', type=float, default=100.0, help='Iterasi maksimal')
    parser.add_argument('--final_temperature', type=float, default=0.1, help='Iterasi maksimal')
    parser.add_argument('--cooling_rate', type=float, default=0.99, help='Iterasi maksimal')

    # Argumen untuk genetic algorithm
    parser.add_argument('--population', type=int, default=50, help='Ukuran populasi, default 50')
    parser.add_argument('--iteration', type=int, default=100, help='Jumlah iterasi, default 100')
    parser.add_argument('--method', type=str, default='rank', choices=['rank', 'roulette'], help='Metode seleksi, default rank')


    args = parser.parse_args()

    # validasi argumen lokasi file
    if not os.path.isfile(args.input_file):
        print(f"Error: File input '{args.input_file}' tidak ditemukan.")
        return
    
    # validasi input algoritma sideways move hill climbing
    if args.algoritma == 'sideways_move' and args.sideways < 1:
        print("Error: Jumlah maksimum sideways minimal 1.")
        return
    
    # validasi input algoritma random restart hill climbing
    if args.algoritma == 'random_restart' and args.restarts < 1:
        print("Error: Jumlah restart minimal 1.")
        return
    
    # validasi input stochastic hill climbing
    if args.algoritma == 'stochastic' and args.max_iter < 1:
        print("Error: Iterasi maksimal harus lebih dari 0.")
        return
    
    # validasi input simulated annealing
    if args.algoritma == 'simulated_annealing':
        if args.initial_temperature <= 0:
            print("Error: Temperatur awal harus lebih dari 0.")
            return
        
        if args.final_temperature <= 0:
            print("Error: Temperatur akhir harus lebih dari 0.")
            return
        
        if args.final_temperature > args.initial_temperature:
            print("Error: Nilai dari temperatur awal harus lebih besar dari temperature akhir")
            return
        
        if args.cooling_rate <= 0 or args.cooling_rate >= 1:
            print("Error: Nilai dari cooling rate diantara 0 dan 1")
            return
    
    # validasi input genetic algorithm
    if args.algoritma == 'genetic':
        if args.population < 2:
            print("Error: Ukuran populasi minimal adalah 2.")
            return
        if args.iteration < 1:
            print("Error: Jumlah iterasi minimal adalah 1.")
            return

    # Memanggil file loader
    input_data = load_input(args.input_file)
    print("Input data berhasil dimuat.")

    # cek format input
    if not cek_format_input(input_data):
        print("Error: Format file input tidak sesuai.")
        return
    
    print("Format file input dan argumen valid.")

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
    cost_restart = None
    cost_decrease = None
    durasi = None 
    # Memanggil Algoritma
    if args.algoritma == "genetic":
        # Pastikan fungsi genetic Anda mengembalikan (solusi_akhir, riwayat_cost)
        final_solution, cost_history = genetic(input_data, args.population, args.iteration, args.method)
    
    elif args.algoritma == 'steepest_ascent':
        # Pastikan fungsi steepest_ascent mengembalikan (solusi, riwayat_cost, total_iterasi)
        final_solution, cost_history, _, durasi = steepest_ascent(input_data, silent=args.silent)
    
    elif args.algoritma == 'sideways_move':
        # Pastikan fungsi sideways_move mengembalikan (solusi, riwayat_cost, total_iterasi)
        final_solution, cost_history, _, durasi = sideways_move(input_data, maximum_sideways=args.sideways)
    
    elif args.algoritma == 'random_restart':
        # Pastikan fungsi random_restart mengembalikan (solusi_terbaik, cost_terbaik, riwayat_cost_global)
        final_solution, cost_restart, cost_decrease, _, durasi = random_restart(input_data, maximum_restart=args.restarts, silent=args.silent)
    
    elif args.algoritma == "simulated_annealing":
        final_solution, cost_history = simulated_annealing(input_data, args.initial_temperature, args.final_temperature, args.cooling_rate)

    elif args.algoritma == "stochastic":
        final_solution, cost_history = stochastic_hill_climbing(input_data, max_iterations=args.max_iter)

    # Setelah algoritma berjalan, tampilkan output dan plot jika hasilnya ada
    if durasi :
        print('durasi dari algortima :', durasi, 'detik')
        print("\nMenyimpan dalam file excel")

        # mengecek folder output ada atau tidak
        if not os.path.exists('output'):
            os.makedirs('output')
        
        # buat folder pake timestamp
        timestamp = int(time.time())
        output_folder = f"output/jadwal_{args.algoritma}_{timestamp}"
        os.makedirs(output_folder)

        # buat template jadwal ruangan dalam dataframe
        jadwal_ruangan = {}
        hari_kuliah = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat"]
        jam_perkuliahan = range(7, 18)

        # print(final_solution)

        for ruangan in input_data["ruangan"]:
            rows = []
            for jam in jam_perkuliahan:
                row = {"Waktu": jam}
                for hari in hari_kuliah:
                    row[hari] = ""
                rows.append(row)
            jadwal_ruangan[ruangan["kode"]] = pd.DataFrame(rows, columns=["Waktu", *hari_kuliah])

            # ngemasukin jadwal, asumsi index 0 adalah hasil terbaik
            for sesi in final_solution:
                hari, jam, kode_ruangan = sesi
                # buat huruf pertama hari jadi kapital
                hari = hari.capitalize()
                if kode_ruangan == ruangan["kode"]:
                    jadwal_ruangan[ruangan["kode"]].loc[jadwal_ruangan[ruangan["kode"]]["Waktu"] == jam, hari] = final_solution[sesi]

            # simpan ke excel
            output_path = os.path.join(output_folder, f"jadwal_ruangan_{ruangan['kode']}.xlsx")
            jadwal_ruangan[ruangan["kode"]].to_excel(output_path, index=False)
            print(f"Jadwal ruangan {ruangan['kode']} disimpan di {output_path}")
    
    if final_solution and cost_history :
        plot_cost_history(cost_history, args.algoritma.replace('_', ' ').title())
    elif cost_decrease and cost_restart :
        plot_cost_history(cost_restart, args.algoritma.replace('_', ' ').title())
        plot_cost_history(cost_decrease, args.algoritma.replace('_', ' ').title())
    else:
        print("Eksekusi algoritma tidak menghasilkan solusi.")

if __name__ == "__main__":
    main()