# Tubes-AI-1

### Stochastic Hill Climbing Algortihm

Algoritma Stochastic Hill Climbing adalah algoritma local search yang mencari solusi secara bertahap dengan mengambil sebuah successor random dari state saat ini, kemudian membandingkan antara nilai objective function dari state sekarang dan nilai objective function dari successor yang diambil. Dapat dipanggil dengan instruksi CLI berikut:

```bash
python3 scheduler.py <file_input_path.json> stochastic --max_iter <int>
```

#### Daftar Argumen

1. **file_input_path.json**  
    Merupakan lokasi input file berupa JSON file dengan format sesuai spesifikasi.

2. **max_iter**  
    jumlah pengulangan maksimal yang dilakukan.

#### Output

Output berupa statistik komputasi seperti waktu komputasi dan state hasil akhir yang ditunjukkan pada terminal. Hasil penjadwalan tiap ruangan disimpan pada file xlsx di folder output dengan flag nama genetic dan timestamp dari runtime.

### Simulated Annealing Algortihm

Algoritma ini mencari solusi dengan cara menjelajahi berbagai kemungkinan secara luas di awal pencarian dan secara bertahap mengurangi eksplorasi untuk fokus pada solusi yang lebih baik. Dapat dipanggil dengan instruksi CLI berikut:

```bash
python3 scheduler.py <file_input_path.json> simulated_annealing
```

#### Daftar Argumen

1. **file_input_path.json**  
    Merupakan lokasi input file berupa JSON file dengan format sesuai spesifikasi.

#### Output

Output berupa statistik komputasi seperti waktu komputasi dan state hasil akhir yang ditunjukkan pada terminal. Untuk grafik temperatur seiring waktu ditunjukkan pada grafik mathplotlib. Hasil penjadwalan tiap ruangan disimpan pada file xlsx di folder output dengan flag nama genetic dan timestamp dari runtime.

### Genetic Algorithm

Menggunakan metode crossover dan mutasi untuk mencari jadwal yang paling optimal. Dapat dipanggil dengan instruksi CLI berikut:

```bash
python3 scheduler.py <file_input_path.json> genetic --iteration <int> --population <int> --method <str>
```

#### Daftar Argumen

1. **file_input_path.json**  
    Merupakan lokasi input file berupa JSON file dengan format sesuai spesifikasi.

2. **iteration**  
    jumlah pengulangan crossover dan mutasi yang dilakukan.

3. **population**  
    jumlah maksimum populasi yang ada dalam daftar, initial generation akan langsung memberikan anggota dengan nilai random sejumlah populasi. Akan dipilih anggota terbaik sebanyak populasi untuk tiap iterasi.

4. **method**  
    Argumen untuk menentukan metode pemilihan parent untuk crossover yakni:
    
    a. rank  
    Melakukan crossover pada 10% terbaik populasi. Memiliki kelebihan waktu eksekusi lebih baik dan kecepatan menuju konvergen yang lebih cepat (meski ya ga mungkin melebihi maximum computational frontire yah), namun memiliki kekurangan dimana akan mengeliminasi secara strict anggota yang bukan 10% terbaik sehingga variasi solusinya ketat.
    
    b. roulette  
    Melakukan roullete dengan perhitungan probabilitas yang lebih tinggi pada calon parent yang fitness scorenya lebih rendah. Kelebihannya, variasi solusi menjadi lebih baik dan membuka kesempatan anggota dengan fitness buruk untuk memberikan opsi agar tidak terjebak di local optima. Kekurangannya memiliki waktu komputasi yang lebih lama dan lebih berat.

#### Output

Output berupa statistik komputasi seperti waktu komputasi, state hasil akhir, fitness akhir yang ditunjukkan pada terminal. Untuk grafik fitness seiring waktu ditunjukkan pada grafik mathplotlib. Hasil penjadwalan tiap ruangan disimpan pada file xlsx di folder output dengan flag nama genetic dan timestamp dari runtime 
