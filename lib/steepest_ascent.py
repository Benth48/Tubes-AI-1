# Tubes-AI-1/lib/simul.py
import copy
import random
from .utils import initial_state, load_input, objective_function


def steepest_ascent(input_data) :    
    print('steepest ascent module')
    solusi = initial_state(input_data)
    cost_function=objective_function(input_data,solusi)
    ruangan = [i['kode'] for i in input_data['ruangan']] 
    hari = ['senin', 'selasa', 'rabu', 'kamis', 'jumat']
    jam = list(range(7,18))
    while True :
        count=0
        for jwl in solusi :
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
            if cost_function_new<cost_function :
                cost_function=cost_function_new
                solusi=copy.deepcopy(neighbor)
                count+=1
        if count!=0 :
            break
    return solusi,cost_function

        
    