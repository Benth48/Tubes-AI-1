# Tubes-AI-1/lib/sideways_move.py
import copy
import random
from .utils import initial_state, objective_function, display_schedule
import time

def sideways_move(input_data, maximum_sideways) : 
    print("\n=== Sideways Move Hill Climbing Algorithm ===\n")   
    waktu_mulai = time.perf_counter()
    solusi_awal = initial_state(input_data)
    solusi=copy.copy(solusi_awal)
    cost_function=[objective_function(input_data,solusi)]
    ruangan = [i['kode'] for i in input_data['ruangan']] 
    hari = ['senin', 'selasa', 'rabu', 'kamis', 'jumat']
    jam = list(range(7,18))
    sideways_change=0
    iter=0
    while True :
        count=False
        for jwl in list(solusi.keys()) :
            neighbor = copy.deepcopy(solusi)
            hari_acak = random.choice(hari)
            jam_acak = random.choice(jam)
            ruangan_acak = random.choice(ruangan)
            slot = (hari_acak, jam_acak, ruangan_acak)
            list_key = list(neighbor.keys())
            list_key.remove(jwl)
            if slot not in neighbor :
                neighbor[slot] = neighbor.pop(jwl)
            else :
                key = random.sample(list_key,1)[0]
                neighbor[jwl],neighbor[key]=neighbor[key],neighbor[jwl]
            cost_function_new= objective_function(input_data,neighbor)
            if cost_function_new<=cost_function[-1] :
                if cost_function_new==cost_function[-1] :
                    sideways_change+=1
                else :
                    sideways_change=0
                cost_function.append(cost_function_new)
                solusi=copy.deepcopy(neighbor)
                count=True
                break
            else : 
                neighbor=copy.deepcopy(solusi)
        iter +=1           
        if not count or cost_function[-1]==0 or sideways_change==maximum_sideways:
            break
    waktu_selesai = time.perf_counter()
    durasi = waktu_selesai-waktu_mulai
    print('solusi awal : ')
    display_schedule(solusi_awal,input_data)
    print('cost awal :', cost_function[0] )
    print('\nsolusi akhir :')
    display_schedule(solusi, input_data)
    print('cost akhir :', cost_function[-1], "\n")
    return solusi,cost_function,iter, durasi

        
    