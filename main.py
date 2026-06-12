import streamlit as st
import pandas as pd
import networkx as nx
from pyvis.network import Network
import streamlit.components.v1 as components
import tempfile

# ==========================================
# 1. KONFIGURASI HALAMAN STREAMLIT
# ==========================================
st.set_page_config(
    page_title="DSS Rekomendasi Wisata Bali",
    page_icon="🗺️",
    layout="wide"
)

# ==========================================
# 2. FUNGSI UNTUK MEMBACA DATA
# ==========================================
@st.cache_data
def load_data():
    try:
        places_df = pd.read_csv("places.csv")
        edges_df = pd.read_csv("edges.csv")
        return places_df, edges_df
    except FileNotFoundError:
        st.error("⚠️ File 'places.csv' atau 'edges.csv' tidak ditemukan!")
        st.stop()

places_df, edges_df = load_data()

# ==========================================
# 3. MEMBANGUN STRUKTUR DATA GRAPH
# ==========================================
G = nx.Graph()

for index, row in places_df.iterrows():
    G.add_node(
        row['id'], 
        nama=row['nama'], 
        kota=row['kota'], 
        kategori=row['kategori']
    )

for index, row in edges_df.iterrows():
    G.add_edge(
        row['from_id'], 
        row['to_id'], 
        jarak_km=row['jarak_km'],
        waktu_menit=row['waktu_menit'],
        biaya=row['biaya_transport']
    )

# ==========================================
# 4. TAMPILAN ANTARMUKA APLIKASI (UI)
# ==========================================
st.title("🗺️ DSS Rekomendasi Rute Wisata Bali")
st.markdown("Sistem Pendukung Keputusan berbasis **Graph** & algoritma **Dijkstra**.")

col1, col2 = st.columns([1, 2])

with col1:
    st.header("🎯 Input Keputusan")
    tempat_dict = dict(zip(places_df['id'], places_df['nama']))
    pilihan_tempat = list(tempat_dict.items())
    
    start_point = st.selectbox(
        "Pilih Titik Keberangkatan (Start):",
        options=pilihan_tempat,
        format_func=lambda x: x[1]
    )[0]
    
    end_point = st.selectbox(
        "Pilih Tujuan Akhir (Destination):",
        options=pilihan_tempat,
        format_func=lambda x: x[1],
        index=len(pilihan_tempat)-1 if len(pilihan_tempat) > 1 else 0
    )[0]
    
    kriteria = st.radio(
        "Pilih Kriteria Optimasi:",
        ("Jarak Terpendek (Km)", "Waktu Tercepat (Menit)", "Biaya Termurah (Rupiah)")
    )
    
    weight_map = {
        "Jarak Terpendek (Km)": "jarak_km",
        "Waktu Tercepat (Menit)": "waktu_menit",
        "Biaya Termurah (Rupiah)": "biaya"
    }
    selected_weight = weight_map[kriteria]

with col2:
    st.header("📊 Hasil Keputusan Rute")
    
    if start_point == end_point:
        st.info("Lokasi keberangkatan dan tujuan sama.")
    elif not nx.has_path(G, start_point, end_point):
        st.error("Tidak ada jalur yang menghubungkan kedua lokasi tersebut.")
    else:
        # ==========================================
        # 5. ALGORITMA DIJKSTRA
        # ==========================================
        best_path_ids = nx.dijkstra_path(G, source=start_point, target=end_point, weight=selected_weight)
        
        total_jarak = total_waktu = total_biaya = 0
        best_edges = [] # Menyimpan pasangan edge yang masuk rute terbaik
        
        for i in range(len(best_path_ids)-1):
            u = best_path_ids[i]
            v = best_path_ids[i+1]
            best_edges.extend([(u, v), (v, u)]) # Graph undirected
            edge_data = G.get_edge_data(u, v)
            total_jarak += edge_data['jarak_km']
            total_waktu += edge_data['waktu_menit']
            total_biaya += edge_data['biaya']

        st.success(f"Rute optimal berdasarkan **{kriteria}** ditemukan!")
        m1, m2, m3 = st.columns(3)
        m1.metric("Jarak Total", f"{total_jarak} Km")
        m2.metric("Waktu Total", f"{total_waktu} Menit")
        m3.metric("Biaya Total", f"Rp {total_biaya:,}")
        
        st.write("**Jalur:** " + " ➔ ".join([tempat_dict[node] for node in best_path_ids]))

# ==========================================
# 6. VISUALISASI GRAPH INTERAKTIF (PYVIS)
# ==========================================
st.divider()
st.header("🕸️ Visualisasi Jaringan Interaktif (Real-Time)")
st.markdown("💡 *Tips: Anda dapat men-zoom (scroll), menggeser (drag), dan mengarahkan kursor (hover) ke titik untuk melihat nama wisata secara rapi tanpa menumpuk.*")

# Inisialisasi Graph Interaktif
net = Network(height="600px", width="100%", bgcolor="#ffffff", font_color="#333333")

# Menambahkan Nodes ke Pyvis
for node in G.nodes():
    data = G.nodes[node]
    hover_text = f"{data['nama']}\nKategori: {data['kategori']}\nKota: {data['kota']}"
    
    # Warna dan Ukuran Default
    color = "#bdc3c7" # Abu-abu
    size = 15
    
    # Kustomisasi jika node termasuk dalam Rute Terbaik
    if 'best_path_ids' in locals():
        if node == best_path_ids[0]:
            color = "#2ecc71" # Hijau (Start)
            size = 30
        elif node == best_path_ids[-1]:
            color = "#e74c3c" # Merah (Tujuan Akhir)
            size = 30
        elif node in best_path_ids:
            color = "#f1c40f" # Kuning (Transit)
            size = 25

    net.add_node(node, label=data['nama'], title=hover_text, color=color, size=size)

# Menambahkan Edges ke Pyvis
for u, v in G.edges():
    data = G.get_edge_data(u, v)
    hover_text = f"Jarak: {data['jarak_km']} km | Waktu: {data['waktu_menit']} mnt | Biaya: Rp {data['biaya']}"
    
    color = "#E0E0E0"
    width = 1
    
    # Tebalkan dan warnai biru jika merupakan Rute Terbaik
    if 'best_edges' in locals() and (u, v) in best_edges:
        color = "#3498db"
        width = 4

    net.add_edge(u, v, title=hover_text, color=color, width=width)

# Atur Fisika Jaringan (Mencegah Menumpuk)
net.barnes_hut(gravity=-5000, central_gravity=0.3, spring_length=150)

# Render Graph ke Streamlit
try:
    path = tempfile.gettempdir()
    net.save_graph(f"{path}/graph.html")
    with open(f"{path}/graph.html", "r", encoding="utf-8") as f:
        html_data = f.read()
    components.html(html_data, height=620)
except Exception as e:
    st.error(f"Gagal memuat graph interaktif: {e}")

st.caption("🟢 Titik Awal | 🔴 Titik Akhir | 🟡 Titik Transit | 🔵 Garis Biru: Rute DSS")

# ==========================================
# 7. DATA RELASIONAL
# ==========================================
with st.expander("Lihat Dataset Mentah"):
    st.dataframe(places_df, use_container_width=True)
    st.dataframe(edges_df, use_container_width=True)