import json
import random
# File Loader
def load_input(file_path):
    with open(file_path, 'r') as file:
        data = json.load(file)
    return data

# Kendala : bisa jadi 1 matkul dengan sks yg berbeda didefinisikan di waktu yang sama
def initial_state(input_data) :
    jadwal = {}
    ruangan = [i['kode'] for i in input_data['ruangan']] 
    hari = ['senin', 'selasa', 'rabu', 'kamis', 'jumat']
    jam = list(range(7,18))
    for j in input_data['kelas_mata_kuliah'] :
        jadwal[j['kode']] = []
        for _ in range (j['sks']) :
            kelas = {
                     'hari' : random.choice(hari),
                     'jam_mulai' : random.choice(jam),
                     'ruangan' : random.choice(ruangan)}
            jadwal[j['kode']].append(kelas)
    return jadwal


def objective_function(input_data, state):
    konflik=0
    for mhs in input_data['mahasiswa'] :
        for i in range(len(mhs['daftar_mk'])) :
            for j in range(i+1,len(mhs['daftar_mk'])) :
                konflik+=cek_konflik_mahasiswa(state[mhs['daftar_mk'][i]],state[mhs['daftar_mk'][j]])
    for kls in state :
        for jdw in state[kls]:
            for rgn in input_data['ruangan'] :
                if jdw['ruangan'] == rgn['kode'] :
                    kuota_rgn = rgn['kuota']
            for kmk in input_data['kelas_mata_kuliah'] :
                if kmk['kode'] == kls :
                    kuota_kmk = kmk['jumlah_mahasiswa']
            if kuota_kmk>kuota_rgn :
                konflik+=(kuota_kmk-kuota_rgn)
    return konflik

def cek_konflik_mahasiswa (mk1,mk2) :
    konflik_kelas=0
    for kelas1 in mk1 :
        for kelas2 in mk2 :
            if kelas1['hari']==kelas2['hari'] and kelas1['jam_mulai']==kelas2['jam_mulai'] :
                konflik_kelas+=2
    return konflik_kelas
