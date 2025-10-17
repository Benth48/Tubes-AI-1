import json
import random
import matplotlib.pyplot as plt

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

def plot_cost_history(cost_history, algorithm_name):
    """
    Menampilkan plot dari riwayat nilai cost function terhadap iterasi/langkah perbaikan.
    """
    plt.figure(figsize=(10, 6))
    plt.plot(cost_history, marker='o', linestyle='-', markersize=4)
    plt.title(f'Konvergensi Cost Function - Algoritma {algorithm_name}')
    plt.xlabel('Iterasi')
    plt.ylabel('Nilai Konflik (Cost)')
    plt.grid(True)
    plt.tight_layout()
    print("\nMenampilkan plot konvergensi. Tutup window plot untuk mengakhiri program.")
    plt.show()


def display_schedule(solution, input_data):
    mk_info = {mk['kode']: mk for mk in input_data['kelas_mata_kuliah']}

    schedule_list = []
    for slot, mk_kode in solution.items():
        hari, jam, ruangan = slot
        jumlah_mahasiswa = mk_info[mk_kode]['jumlah_mahasiswa']
        
        schedule_list.append({
            "kode": mk_kode,
            "jumlah_mahasiswa": jumlah_mahasiswa,
            "hari": hari,
            "jam": jam,
            "ruangan": ruangan
        })

    schedule_list.sort(key=lambda x: (x['kode'], x['hari'], x['jam']))


    print("\n" + "="*80)
    print("HASIL PENJADWALAN")
    print("="*80)
    print(f"{'#':<4} {'KODE':<15} {'JML MHS':<10} {'WAKTU':<25} {'RUANGAN':<20}")
    print(f"-"*80)

    for i, entry in enumerate(schedule_list):
        waktu_str = f"[{entry['hari'].capitalize()}, {entry['jam']}:00]"
        
        print(f"{i+1:<4} {entry['kode']:<15} {entry['jumlah_mahasiswa']:<10} {waktu_str:<25} {entry['ruangan']:<20}")
        
    print("="*80)
