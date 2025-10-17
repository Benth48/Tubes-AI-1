"""
====================================================
Tugas Besar IF3170 - Artificial Intelligence
====================================================

Anggota Kelompok:
    1. 13222033 - Anas Fathurrahman
    2. 

Deskripsi:
    Modul utama untuk menjalankan algoritma local search untuk
    penjadwalan mata kuliah di ITB.


"""

# Import Modules

import json
import argparse

# Modul Genetic Algorithm
from lib.genetic import genetic

# File Loader
def load_input(file_path):
    with open(file_path, 'r') as file:
        data = json.load(file)
    return data


def main():

    # Parsing Argumen
    parser = argparse.ArgumentParser(description='Modul penjadwalan kuliah - Tugas Besar IF3170 : Artificial Intelligence')
    parser.add_argument('input_file', type=str, help='Path ke file input JSON')
    parser.add_argument('algoritma', type=str, choices=['genetic'], help='Algoritma yang digunakan')

    # Perlu follow up update algotritma lain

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
    if args.algoritma == "genetic":
        genetic(input_data, args.population, args.iteration, args.method)
    else:
        print("placeholder untuk algoritma lain")
        pass

if __name__ == "__main__":
    main()