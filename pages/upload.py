import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="Upload Dataset - Nebula Mind", page_icon="📤", layout="wide")

# Inject global styling mapping consistency
st.markdown("""
<style>
.stApp { background: linear-gradient(135deg, #121212 0%, #0B1026 100%); color: #FFFFFF; }
.glass-card { background: rgba(255, 255, 255, 0.03); backdrop-filter: blur(12px); border-radius: 20px; border: 1px solid rgba(108, 99, 255, 0.15); padding: 24px; box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37); }
</style>
""", unsafe_allow_html=True)

st.title("📤 Data Source Management Hub")
st.markdown("Perbarui data analisis Anda dengan mengunggah file spreadsheet terenkripsi.")

st.markdown('<div class="glass-card">', unsafe_allow_html=True)
uploaded_file = st.file_uploader("Pilih file dataset baru (Mendukung ekstensi .csv dan .xlsx)", type=["csv", "xlsx"])

if uploaded_file is not None:
    try:
        filename = uploaded_file.name
        if filename.endswith('.csv'):
            new_df = pd.read_csv(uploaded_file)
        else:
            new_df = pd.read_excel(uploaded_file)
            
        # Write to session state globally
        st.session_state['df'] = new_df
        st.session_state['data_source'] = f"Uploaded File ({filename})"
        
        st.success(f"🎉 Sukses! Dataset baru '{filename}' berhasil di-upload dan diterapkan ke seluruh halaman dashboard.")
        st.dataframe(new_df.head(5))
        
    except Exception as e:
        st.error(f"Terjadi kegagalan pemrosesan struktur file: {e}")
st.markdown('</div>', unsafe_allow_html=True)