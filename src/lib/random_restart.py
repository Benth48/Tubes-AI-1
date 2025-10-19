# Tubes-AI-1/lib/random_restart.py
import copy
import random
from .utils import plot_cost_history, display_schedule
from .steepest_ascent import steepest_ascent
import time

def random_restart(input_data, maximum_restart, silent) :    
    waktu_mulai = time.perf_counter()
    solusi_global = None
    cost_global = float('inf')
    cost_restart = []
    cost_decrease = []
    for i in range (maximum_restart) :
        if not silent :
            print(f'restart ke-{i+1}/{maximum_restart}') 
        solusi_lokal, cost_list_lokal, iter_lokal, _ = steepest_ascent(input_data, silent)
        cost_lokal = cost_list_lokal[-1]
        cost_restart.append(cost_lokal)
        if not silent :
            print(f"Selesai pada iterasi ke-{iter_lokal}. Cost optimum lokal: {cost_lokal}")
        if cost_lokal < cost_global:
            solusi_global = solusi_lokal
            iter_global = iter_lokal
            cost_global = cost_lokal
            cost_decrease.append(cost_global)
            if not silent :
                print(f"terdapat solusi yang memiliki cost lebih kecil yaitu {cost_global} dengan iterasi {iter_global}")
            if cost_global == 0:
                if not silent :
                    print("Telah didapatkan solusi optimum global")
                break
            
    waktu_selesai = time.perf_counter()
    durasi = waktu_selesai-waktu_mulai
    return solusi_global, cost_restart, cost_decrease, iter_global, durasi

        
    