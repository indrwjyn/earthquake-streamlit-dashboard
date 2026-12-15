import streamlit as st
import pandas as pd
import plotly.express as px
from sqlalchemy import create_engine, URL

st.set_page_config(page_title="Earthquake Monitoring Dashboard", layout="wide")

@st.cache_resource
def get_engine():
    url = URL.create(
        drivername="postgresql+psycopg2",
        username=st.secrets["SUPABASE_USER"],
        password=st.secrets["SUPABASE_PASSWORD"],
        host=st.secrets["SUPABASE_HOST"],
        port=int(st.secrets["SUPABASE_PORT"]),
        database=st.secrets["SUPABASE_DB"],
    )
    return create_engine(url)

@st.cache_data(ttl=60)
def load_data():
    engine = get_engine()
    df_clean = pd.read_sql("SELECT * FROM earthquakes_clean ORDER BY time DESC", engine)
    df_summary = pd.read_sql("SELECT * FROM earthquakes_summary WHERE id = 1", engine)
    return df_clean, df_summary

st.title("🌍 Real-Time Earthquake Monitoring Dashboard")

if st.button("Refresh Data from Supabase"):
    st.cache_data.clear()
    st.rerun()

df_clean, df_summary = load_data()

# Filter Kategori Magnitudo (Tugas Pengembangan B)
st.sidebar.header("Filter Data")
kategori_opsi = ["Minor", "Light", "Moderate", "Strong"]
selected_mag = st.sidebar.multiselect(
    "Pilih Kategori Magnitudo:",
    options=kategori_opsi,
    default=kategori_opsi
)

filtered_df = df_clean[df_clean["mag_category"].isin(selected_mag)]

# Metrik Ringkasan
col1, col2, col3, col4 = st.columns(4)
col1.metric("Jumlah Gempa (Terfilter)", len(filtered_df))
col2.metric("Rata-rata Magnitudo", f"{filtered_df['magnitude'].mean():.2f}" if not filtered_df.empty else "0")
col3.metric("Magnitudo Maksimum", f"{filtered_df['magnitude'].max():.2f}" if not filtered_df.empty else "0")
col4.metric("Rata-rata Kedalaman (km)", f"{filtered_df['depth'].mean():.2f}" if not filtered_df.empty else "0")

# Visualisasi (Termasuk Grafik Distribusi Kedalaman - Tugas Pengembangan B)
c1, c2 = st.columns(2)
with c1:
    fig_mag = px.bar(
        filtered_df["mag_category"].value_counts().reset_index(),
        x="mag_category", y="count",
        title="Jumlah Gempa per Kategori Magnitudo",
        labels={"mag_category": "Kategori Magnitudo", "count": "Jumlah"}
    )
    st.plotly_chart(fig_mag, use_container_width=True)

with c2:
    fig_depth = px.histogram(
        filtered_df, x="depth", color="depth_category",
        nbins=30, title="Distribusi Kedalaman Gempa (km)",
        labels={"depth": "Kedalaman (km)", "depth_category": "Kategori Kedalaman"}
    )
    st.plotly_chart(fig_depth, use_container_width=True)

# Peta & Tabel Data
st.subheader("Sebaran Lokasi Gempa")
if not filtered_df.empty:
    st.map(filtered_df[["latitude", "longitude"]].dropna())

st.subheader("Data Gempa Terbaru")
st.dataframe(filtered_df, use_container_width=True)