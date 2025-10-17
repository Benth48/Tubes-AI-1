import json
import random


def initial_state(input_data) :
    jadwal = {}
    ruangan = [i['kode'] for i in input_data['ruangan']] 
    hari = ['senin', 'selasa', 'rabu', 'kamis', 'jumat']
    jam = list(range(7,18))
    for mk in input_data['kelas_mata_kuliah']:
        kode_mk = mk['kode']
        sks = mk['sks']

        sks_terpakai = 0
        while sks_terpakai < sks:
            hari_acak = random.choice(hari)
            jam_acak = random.choice(jam)
            ruangan_acak = random.choice(ruangan)
            
            slot = (hari_acak, jam_acak, ruangan_acak)

            if slot not in jadwal:
                jadwal[slot] = kode_mk
                sks_terpakai += 1
    return jadwal

def objective_function(input_data, state):
    konflik=0
    mata_kuliah = {mk['kode']: mk for mk in input_data['kelas_mata_kuliah']}
    ruangan = {r['kode']: r for r in input_data['ruangan']}
    jadwal_mahasiswa = {}
    for slot, mk_kode in state.items():
        hari, jam, ruang_kode = slot
        for mhs in input_data['mahasiswa']:
            if mk_kode in mhs['daftar_mk']:
                nim = mhs['nim']
                if nim not in jadwal_mahasiswa:
                    jadwal_mahasiswa[nim] = set()

                # Cek apakah mahasiswa sudah ada jadwal di slot (hari, jam) ini
                if (hari, jam) in jadwal_mahasiswa[nim]:
                    konflik += 2 # Terjadi konflik!
                else:
                    jadwal_mahasiswa[nim].add((hari, jam))

        kuota_ruangan = ruangan[ruang_kode]['kuota']
        jumlah_mahasiswa = mata_kuliah[mk_kode]['jumlah_mahasiswa']
        
        if jumlah_mahasiswa > kuota_ruangan:
            selisih = jumlah_mahasiswa - kuota_ruangan
            konflik += selisih
    return konflik
