# LAPORAN PROJECT STRUKTUR DATA
**Implementasi Graph menjadi Decision Support System (DSS)**

**Judul Project:**  
DSS Rekomendasi Wisata Bali Berbasis Graph

**Mata Kuliah:** Struktur Data  
**Sub Materi:** Graph  
**Kelompok:** I PUTU GILANG PRADNYANA  
**NIM:** 2501010067  

---

## BAB 1 – Pendahuluan

### 1.1 Latar Belakang
Bali merupakan destinasi wisata dunia yang menyimpan ribuan tempat wisata menarik, mulai dari pantai, pura, sawah terasering, hingga gunung berapi. Namun, banyak wisatawan mengalami kesulitan dalam menyusun rencana perjalanan yang efisien karena jumlah lokasi yang banyak dan hubungan jarak antar tempat yang kompleks.

Project ini mengimplementasikan **Decision Support System (DSS)** berbasis **struktur data Graph** untuk membantu wisatawan merencanakan rute perjalanan wisata yang optimal di Bali berdasarkan kriteria jarak, waktu tempuh, dan biaya transportasi.

### 1.2 Rumusan Masalah
1. Bagaimana memodelkan tempat wisata di Bali ke dalam bentuk Graph?
2. Bagaimana menerapkan algoritma pencarian jalur terpendek pada sistem rekomendasi wisata?
3. Bagaimana membangun antarmuka interaktif yang user-friendly untuk DSS?

### 1.3 Tujuan
1. Merancang model Graph yang merepresentasikan 30 tempat wisata di Bali.
2. Mengimplementasikan algoritma Dijkstra untuk pencarian rute optimal.
3. Mengembangkan aplikasi web interaktif menggunakan Streamlit.
4. Memberikan rekomendasi rute wisata berdasarkan berbagai kriteria.

### 1.4 Manfaat
- Membantu wisatawan merencanakan perjalanan lebih efisien.
- Menghemat waktu, tenaga, dan biaya perjalanan.
- Menjadi contoh implementasi nyata struktur data Graph dalam dunia nyata.
- Dapat dijadikan dasar pengembangan sistem rekomendasi wisata yang lebih advanced.

---

## BAB 2 – Dasar Teori

### 2.1 Struktur Data Graph
Graph adalah sekumpulan **node** (vertex) dan **edge** yang menghubungkan node tersebut. Dalam project ini digunakan:

- **Jenis Graph**: Undirected Weighted Graph
- **Node**: Mewakili tempat wisata
- **Edge**: Mewakili jalur antar tempat wisata beserta bobot (weight)

### 2.2 Decision Support System (DSS)
DSS adalah sistem yang berbasis komputer dan mendukung pengambilan keputusan manajerial dengan menggabungkan data, model, dan antarmuka pengguna.

### 2.3 Algoritma Dijkstra
**Dijkstra’s Algorithm** adalah algoritma yang digunakan untuk mencari jalur terpendek dari satu node sumber ke semua node lainnya (atau ke node tujuan tertentu) dalam graph berbobot positif.

**Cara Kerja Algoritma Dijkstra:**
1. Inisialisasi jarak semua node sebagai tak hingga, kecuali node awal (0).
2. Masukkan node awal ke dalam priority queue.
3. Selama queue tidak kosong:
   - Ambil node dengan jarak terkecil.
   - Untuk setiap tetangga node tersebut, hitung jarak baru.
   - Jika jarak baru lebih kecil, update jarak dan simpan jalur.
4. Keluarkan hasil jalur terpendek dan total bobotnya.

**Kompleksitas Algoritma**: O((V + E) log V) menggunakan priority queue (binary heap).

---

## BAB 3 – Analisis dan Perancangan

### 3.1 Analisis Masalah
Wisatawan sering bingung memilih urutan kunjungan yang efisien. Sistem ini dirancang untuk menyelesaikan permasalahan tersebut melalui pendekatan Graph.

### 3.2 Desain Graph

**Tabel 3.1 Desain Node (Places)**

| Kolom          | Tipe Data | Keterangan                          |
|----------------|-----------|-------------------------------------|
| id             | Integer   | Identifier unik tempat wisata      |
| nama           | String    | Nama tempat wisata                 |
| kota           | String    | Kabupaten di Bali                  |
| kategori       | String    | Pantai, Religi, Alam, dll          |
| latitude       | Float     | Koordinat latitude                 |
| longitude      | Float     | Koordinat longitude                |
| rating         | Float     | Rating rata-rata (1-5)             |
| harga_tiket    | Integer   | Harga tiket masuk                  |
| deskripsi      | String    | Deskripsi singkat                  |

**Tabel 3.2 Desain Edge (Connections)**

| Kolom             | Tipe Data | Keterangan                          |
|-------------------|-----------|-------------------------------------|
| from_id           | Integer   | ID tempat asal                      |
| to_id             | Integer   | ID tempat tujuan                    |
| jarak_km          | Float     | Jarak dalam kilometer               |
| waktu_menit       | Float     | Estimasi waktu tempuh (menit)       |
| biaya_transport   | Float     | Estimasi biaya transportasi         |
| rating_jalur      | Float     | Rating kualitas jalur               |

- **Total Node**: 30 tempat wisata
- **Jenis Graph**: Undirected Weighted Graph

### 3.3 Use Case Diagram
- Actor: Wisatawan
- Use Case: 
  1. Melihat daftar tempat wisata
  2. Mencari rute single destination
  3. Merencanakan multi-stop tour
  4. Melihat visualisasi graph

### 3.4 Flowchart Sistem
*(Bisa digambar manual atau menggunakan tools seperti draw.io)*
1. User memasukkan input → 
2. Sistem membangun Graph → 
3. User memilih kriteria optimasi → 
4. Jalankan Dijkstra / Nearest Neighbor → 
5. Tampilkan hasil rute + visualisasi

---

## BAB 4 – Implementasi

### 4.1 Teknologi yang Digunakan
- Bahasa: Python 3
- Library: Pandas, NetworkX, Pyvis, Streamlit
- IDE: VS Code

### 4.2 Implementasi Program
- File utama: `app.py`
- Dataset: `places.csv` dan `edges.csv`
- Fungsi utama: `build_graph()`, `find_best_route()`, `multi_stop_route()`

### 4.3 Tampilan Sistem
Sistem memiliki 4 tab utama:
- Home
- Single Route (Dijkstra)
- Multi-Stop Tour
- Visualisasi Graph (Interactive + Static)

---

## BAB 5 – Pengujian dan Analisis

### 5.1 Skenario Pengujian
1. Single Route: Kuta Beach → Uluwatu Temple
2. Multi-Stop: Kuta → Ubud Monkey Forest → Tegallalang → Tanah Lot
3. Visualisasi seluruh graph

### 5.2 Analisis Hasil
Algoritma Dijkstra berhasil menemukan rute dengan bobot minimal sesuai kriteria yang dipilih. Nearest Neighbor memberikan urutan kunjungan yang logis.

### 5.3 Kompleksitas Algoritma
- Dijkstra : O((V + E) log V)
- Pembuatan Graph : O(V + E)
- Multi-stop (Nearest Neighbor) : O(n²)

---

## BAB 6 – Kesimpulan

### 6.1 Kesimpulan
Project ini telah berhasil mengimplementasikan konsep Graph sebagai dasar sebuah Decision Support System. Penggunaan algoritma Dijkstra dan visualisasi interaktif membuktikan bahwa Graph sangat efektif untuk permasalahan optimasi rute dan rekomendasi.

### 6.2 Saran Pengembangan
- Integrasi Google Maps API untuk data jarak real-time
- Implementasi Machine Learning untuk rekomendasi personal
- Penggunaan Graph Database (Neo4j)
- Deploy aplikasi secara online
- Tambah fitur analisis centrality dan community detection

---

## Daftar Pustaka
1. Pedoman Project Struktur Data
2. NetworkX Official Documentation
3. Streamlit Documentation
4. Cormen, T.H. et al. *Introduction to Algorithms* (Bab Dijkstra)

---

**Lampiran**
- Source Code lengkap (`app.py`)
- Dataset (`places.csv` & `edges.csv`)
- Screenshot aplikasi
- Video Demo (link)
- Link GitHub Repository

---

Siap digunakan!  
Silakan copy seluruh teks di atas ke file `Laporan.md`, lalu convert ke PDF jika diperlukan.

---

**Mau saya tambahkan lagi?**
- Contoh tabel hasil pengujian
- Penjelasan kode program
- Gambar flowchart (deskripsi)

Katakan saja jika ada yang ingin ditambah atau diubah! 🚀