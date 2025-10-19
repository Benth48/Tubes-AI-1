# Tubes-AI-1

Anggota Tim :
- Anas Fathurrahman, Teknik Elektro 13222033
- Beni Lesmana, Matematika 10122043
- Muhammad Zakkiy, Matematika 10122074

Kami ucapkan terimakasih kepada Bu Nur Ulfa Maulidevi sebagai dosen pengampu kami dalam mata kuliah Artificial Intelligence IF3170 serta Bu Yani Widyani sebagai kaprodi yang telah memberikan kami kesempatan mengikuti program paket minor AI dan Data Science

Disclaimer : Banyak komentar dan log yang kami tulis dengan bahasa non baku sebagai verifikasi penulisan kode bukanlah hasil LLM dan kami kerjakan sesuai ide kami masing-masing.

Semua algortima dijalankan menggunakan CLI untuk alasan efisiensi dan modularitas dengan dokumentasi sebagai berikut:


### Steepest Ascent Hill Climbing Algorithm
Algoritma Steepest-Ascent Hill Climbing adalah varian dari algoritma Hill Climbing yang pada setiap langkahnya akan mengevaluasi semua kemungkinan keadaan tetangga (neighboring states) dan memilih langkah yang memberikan peningkatan paling signifikan (pendakian paling curam) untuk dituju selanjutnya. Proses ini terus berlanjut hingga mencapai keadaan di mana tidak ada tetangga yang memberikan nilai lebih baik, yang dikenal sebagai optimum lokal. Dapat dipanggil dengan instruksi CLI berikut:
```bash
python3 scheduler.py <file_input.path.json> steepest_ascent 
```
#### Daftar Argumen
1. **file_input_path.json** 
    Merupakan lokasi input file berupa file JSON dengan format sesuai spesifikasi.

2. **silent (Opsional)**
    Merupakan flag untuk menjalankan program dalam mode senyap, yaitu tanpa menghasilkan output print maupun plot sama sekali. 
    Contoh penggunaan: 
```bash
    python3 scheduler.py <file_input_path.json> steepest_ascent --silent
```

#### Output
Output berupa statistik komputasi seperti waktu komputasi, state awal, state hasil akhir, dan nilai objective akhir yang ditunjukkan pada terminal. Untuk grafik nilai objective per iterasi akan ditunjukkan pada grafik matplotlib. Hasil penjadwalan tiap ruangan disimpan pada file xlsx di folder output dengan flag nama stochastic dan timestamp dari runtime.

### Sideways Move Hill Climbing Algorithm
Algoritma Sideways Move Hill Climbing adalah varian dari algoritma Hill Climbing yang memperbolehkan algoritma untuk mengambil langkah ke keadaan tetangga (neighboring state) yang memiliki nilai objective function sama persis dengan keadaan saat ini. Algoritma ini dirancang untuk mengatasi masalah "dataran tinggi permukaan datar" (plateaus), yaitu area di mana semua langkah di sekitarnya tidak memberikan perbaikan tetapi juga tidak lebih buruk. Dapat dipanggil dengan instruksi CLI berikut:
```bash 
python3  scheduler.py <file_input_path.json> sideways_move --sideways <int>
```
#### Daftar Argumen

1. **file_input_path.json**  
    Merupakan lokasi input file berupa JSON file dengan format sesuai spesifikasi.

2. **sideways**  
    Menentukan jumlah maksimum perpindahan menyamping yang diizinkan sebelum pencarian berhenti.

#### Output
Output berupa statistik komputasi seperti waktu komputasi, state awal, state hasil akhir, dan nilai objective akhir yang ditunjukkan pada terminal. Untuk grafik nilai objective per iterasi akan ditunjukkan pada grafik matplotlib. Hasil penjadwalan tiap ruangan disimpan pada file xlsx di folder output dengan flag nama sideways_move dan timestamp dari runtime.

### Random Restart Hill Climbing Algorithm
Random-Restart Hill Climbing adalah sebuah algoritma pencarian yang mengatasi kelemahan utama dari algoritma Hill Climbing standar dengan cara menjalankan proses Hill Climbing berulang kali, di mana setiap pengulangan dimulai dari titik awal yang dipilih secara acak. Hasil terbaik dari semua pengulangan tersebut kemudian disimpan sebagai solusi akhir. Dapat dipanggil dengan instruksi CLI berikut:
```bash 
python3  scheduler.py <file_input_path.json> random_restart --restart <int>
```
#### Daftar Argumen

1. **file_input_path.json**  
    Merupakan lokasi input file berupa JSON file dengan format sesuai spesifikasi.

2. **restart**  
    Menentukan jumlah maksimum pengulangan (restart) yang diizinkan sebelum pencarian berhenti.
    
3. **silent (Opsional)**
    Merupakan flag untuk menjalankan program dalam mode senyap, yaitu tanpa menghasilkan output print maupun plot sama sekali. 
    Contoh penggunaan: 
```bash
    python3 scheduler.py <file_input_path.json> random_restart --restart <int> --silent
```

#### Output
Output berupa statistik komputasi seperti durasi eksekusi, serta visualisasi keadaan awal dan keadaan akhir di setiap pengulangan (restart) yang ditampilkan di terminal. Selain itu, sebuah grafik yang menunjukkan perubahan nilai cost function di setiap pengulangan (restart) dan grafik ketika mendapatkan solusi yang lebih baik pada suatu pengulangan (restart) akan ditampilkan menggunakan Matplotlib. Hasil penjadwalan tiap ruangan disimpan pada file xlsx di folder output dengan flag nama random_restart dan timestamp dari runtime.

### Stochastic Hill Climbing Algorithm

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

### Simulated Annealing Algorithm

Algoritma ini mencari solusi dengan cara menjelajahi berbagai kemungkinan secara luas di awal pencarian dan secara bertahap mengurangi eksplorasi untuk fokus pada solusi yang lebih baik. Dapat dipanggil dengan instruksi CLI berikut:

```bash
python3 scheduler.py <file_input_path.json> simulated_annealing --initial_temperature <float> --final_temperature <float> --cooling_rate <float>
```

#### Daftar Argumen

1. **file_input_path.json**  
    Merupakan lokasi input file berupa JSON file dengan format sesuai spesifikasi.
2. **initial_temperature**
   Temperatur awal algoritma.
3. **final_temperature**
   Temperatur akhir algoritma.
4. **cooling_rate**
   Parameter yang menentukan seberapa cepat temperatur diturunkan selama proses optimisasi.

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

Output berupa statistik komputasi seperti waktu komputasi, state hasil akhir, fitness akhir yang ditunjukkan pada terminal. Untuk grafik fitness seiring waktu ditunjukkan pada grafik matplotlib. Hasil penjadwalan tiap ruangan disimpan pada file xlsx di folder output dengan flag nama genetic dan timestamp dari runtime 
