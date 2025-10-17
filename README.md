# Tubes-AI-1

### Genetic Algorithm

Menggunakan metode crossover dan mutasi untuk mencari jadwal yang paling optimal. Dapat dipanggil dengan instruksi CLI berikut:

```bash
python3 scheduler.py <file_input_path.json> genetic --iteration <int> --population <int> --method <str>
```

#### Daftar Argumen

1. **file_input_path.json**  
    Merupakan lokasi input file berupa JSON file dengan format sesuai spesifikasi.  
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
