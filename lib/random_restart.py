# Tubes-AI-1/lib/random_restart.py
import copy
import random
from .utils import initial_state, objective_function
from .steepest_ascent import steepest_ascent


def random_restart(input_data, maximum_restart) :    
    print('random restart module')
    print("Input data:", input_data)
    solusi_terbaik_global = None
    cost_terbaik_global = float('inf')
    print(f"Memulai Random Restart Hill Climbing dengan {maximum_restart} kali restart.")
    for i in range (maximum_restart) :
        print(f'restart ke-{i+1}/{maximum_restart}') 
        solusi_lokal, cost_list_lokal, iter_lokal = steepest_ascent(input_data)
        cost_final_lokal = cost_list_lokal[-1]
        print(f"Selesai pada iterasi ke-{iter_lokal}. Cost optimum lokal: {cost_final_lokal}")
        if cost_final_lokal < cost_terbaik_global:
            cost_terbaik_global = cost_final_lokal
            solusi_terbaik_global = solusi_lokal
            iter_global = iter_lokal
            print(f"terdapat solusi yang memiliki cost lebih kecil yaitu {cost_terbaik_global} dengan iterasi {iter_global}")
            if cost_terbaik_global == 0:
                print("Telah didapatkan solusi optimum global")
                break
    print(solusi_terbaik_global, cost_terbaik_global, iter_global)

    return solusi_terbaik_global, cost_terbaik_global, iter_global

        
    