# Tubes-AI-1/lib/random_restart.py
import copy
import random
from .utils import plot_cost_history, display_schedule
from .steepest_ascent import steepest_ascent
import time

def random_restart(input_data, maximum_restart) :    
    waktu_mulai = time.perf_counter()
    solusi_global = None
    cost_global = float('inf')
    for i in range (maximum_restart) :
        print(f'restart ke-{i+1}/{maximum_restart}') 
        solusi_lokal, cost_list_lokal, iter_lokal, _ = steepest_ascent(input_data)
        display_schedule(solusi_lokal, input_data)
        cost_lokal = cost_list_lokal[-1]
        print(f"Selesai pada iterasi ke-{iter_lokal}. Cost optimum lokal: {cost_lokal}")
        if cost_lokal < cost_global:
            cost_list_global = cost_list_lokal
            solusi_global = solusi_lokal
            iter_global = iter_lokal
            cost_global = cost_lokal
            print(f"terdapat solusi yang memiliki cost lebih kecil yaitu {cost_global} dengan iterasi {iter_global}")
            if cost_global == 0:
                print("Telah didapatkan solusi optimum global")
                plot_cost_history(cost_list_lokal, f'random restart dengan restart ke {i+1}/{maximum_restart}')
                break
            
        plot_cost_history(cost_list_lokal, f'random restart dengan restart ke {i+1}/{maximum_restart}')
    waktu_selesai = time.perf_counter()
    durasi = waktu_selesai-waktu_mulai
    return solusi_global, cost_list_global, iter_global, durasi

        
    