# 🌍 Real-Time Earthquake Monitoring Dashboard

Pipeline data *end-to-end* (ETL) dan dashboard visualisasi interaktif untuk memantau aktivitas gempa bumi secara *real-time* berdasarkan data dari **USGS Earthquake API**.

## 📸 Tampilan Dashboard

### Ringkasan Metrik & Distribusi Gempa
![Dashboard Overview](assets/dashboard-overview.png)

### Peta Sebaran Lokasi & Data Gempa Terbaru
![Dashboard Map and Table](assets/dashboard-map-table.png)

## 🏗️ Arsitektur Sistem

1. **Extract (Google Colab & Python):** Mengambil data gempa terbaru dalam format GeoJSON dari USGS API dan melakukan *flattening* struktur JSON menjadi format tabular.
2. **Transform (PySpark):**
   - Validasi skema data, pembersihan nilai kosong/tidak valid, dan penghapusan duplikat berdasarkan `id`.
   - Klasifikasi kategori magnitudo (`Minor`, `Light`, `Moderate`, `Strong`).
   - Klasifikasi kategori kedalaman (`Shallow`, `Intermediate`, `Deep`).
   - Perhitungan agregasi statistik (jumlah gempa, rata-rata magnitudo, magnitudo maksimum, dan rata-rata kedalaman).
3. **Load (Supabase / PostgreSQL):** Menyimpan data bersih ke tabel `earthquakes_clean` dan ringkasan statistik ke tabel `earthquakes_summary` menggunakan mekanisme `UPSERT` (`ON CONFLICT DO UPDATE`) via SQLAlchemy dan Psycopg2.
4. **Visualize (Streamlit Community Cloud):** Menampilkan metrik ringkasan, grafik distribusi magnitudo dan kedalaman (Plotly), filter kategori magnitudo, peta sebaran lokasi gempa, serta tombol pembaruan data langsung dari database.

## 📂 Struktur Repository

- `app.py` — Aplikasi utama dashboard interaktif Streamlit.
- `requirements.txt` — Daftar dependensi Python (`streamlit`, `pandas`, `sqlalchemy`, `psycopg2-binary`, `plotly`).
- `assets/` — Dokumentasi tangkapan layar tampilan dashboard.
- `README.md` — Dokumentasi proyek.

## ⚙️ Konfigurasi & Menjalankan Secara Lokal

1. **Clone repository:**
   ```bash
   git clone [https://github.com/indrwjyn/earthquake-streamlit-dashboard.git](https://github.com/indrwjyn/earthquake-streamlit-dashboard.git)
   cd earthquake-streamlit-dashboard