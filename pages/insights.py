import streamlit as st
import pandas as pd
import numpy as np

# 1. Konfigurasi Halaman Modul
st.set_page_config(page_title="AI Insights - Nebula Mind", page_icon="✨", layout="wide")

# 2. Injeksi Style Glassmorphism
st.markdown("""
<style>
.stApp { background: linear-gradient(135deg, #121212 0%, #0B1026 100%); color: #FFFFFF; }
.glass-card { background: rgba(255, 255, 255, 0.03); backdrop-filter: blur(12px); border-radius: 20px; border: 1px solid rgba(108, 99, 255, 0.15); padding: 24px; margin-bottom: 20px; }
</style>
""", unsafe_allow_html=True)

st.title("✨ AI-Like Automated Operational Insight Generator")

# 3. Pengecekan Keberadaan Data di Session State
if 'df' not in st.session_state or st.session_state['df'] is None:
    st.warning("Data kosong. Silakan upload dataset atau pastikan dataset default termuat di halaman utama.")
else:
    df = st.session_state['df']
    
    # KARTU 1: Diagnostik Kualitas Data
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown("### 🛑 Anomalies & Quality Control Diagnostics")
    st.write(f"▪️ **Missing Values Check:** Dataset saat ini menyimpan sebanyak **{df.isna().sum().sum()}** baris bernilai kosong.")
    st.write(f"▪️ **Duplicate Index Check:** Ditemukan **{df.duplicated().sum()}** baris entitas record duplikat terdeteksi.")
    st.markdown('</div>', unsafe_allow_html=True)
    
    # KARTU 2: Ringkasan Fitur Numerik
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown("### 🔢 Numeric Features Key Insights Matrix")
    num_cols = df.select_dtypes(include=[np.number]).columns
    
    for col in num_cols:
        st.write(f"📊 **Kolom `{col}`**:")
        col_m1, col_m2, col_m3, col_m4 = st.columns(4)
        col_m1.write(f"Rata-rata (Mean): {df[col].mean():.2f}")
        col_m2.write(f"Nilai Tengah (Median): {df[col].median():.2f}")
        col_m3.write(f"Nilai Terendah (Min): {df[col].min():.2f}")
        col_m4.write(f"Nilai Tertinggi (Max): {df[col].max():.2f}")
        st.markdown("---")
    st.markdown('</div>', unsafe_allow_html=True)

    # KARTU 3: Analisis Korelasi Tertinggi (Sudah Diperbaiki & Anti-Error)
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown("### ⚡ Critical Path Correlation Insights")
    
    if len(num_cols) > 1:
        # 1. Hitung korelasi absolut
        corr_mat = df[num_cols].corr().abs()
        
        # 2. Ubah matriks menjadi array NumPy yang bisa dimodifikasi (.copy())
        corr_values = corr_mat.to_numpy().copy()
        
        # 3. Isi nilai diagonal (hubungan variabel dengan dirinya sendiri) menjadi 0
        np.fill_diagonal(corr_values, 0)
        
        # 4. Buat DataFrame baru dari hasil copy tadi agar bisa di-unstack dengan aman
        corr_mat_clean = pd.DataFrame(corr_values, index=corr_mat.index, columns=corr_mat.columns)
        
        # 5. Cari korelasi tertinggi
        max_corr_idx = corr_mat_clean.unstack().idxmax()
        max_corr_val = corr_mat_clean.unstack().max()
        
        st.success(f"🔥 **Korelasi Linier Tertinggi:** Kolom **{max_corr_idx[0]}** dan **{max_corr_idx[1]}** memiliki nilai koefisien korelasi tertinggi sebesar **{max_corr_val:.2f}**.")
    else:
        st.info("Fitur angka tidak mencukupi untuk dihitung korelasi antarkolomnya.")
        
    st.markdown('</div>', unsafe_allow_html=True)