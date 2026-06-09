import streamlit as st
import pandas as pd
from io import BytesIO

st.set_page_config(page_title="Settings - Nebula Mind", page_icon="⚙️", layout="wide")

st.markdown("""
<style>
.stApp { background: linear-gradient(135deg, #121212 0%, #0B1026 100%); color: #FFFFFF; }
.glass-card { background: rgba(255, 255, 255, 0.03); backdrop-filter: blur(12px); border-radius: 20px; border: 1px solid rgba(108, 99, 255, 0.15); padding: 24px; }
</style>
""", unsafe_allow_html=True)

st.title("⚙️ Workspace Preferences & Global Settings")

if 'df' not in st.session_state or st.session_state['df'] is None:
    st.warning("Data kosong.")
else:
    df = st.session_state['df']
    
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown("### 🎨 Theme Customization Management Toggle")
    theme_choice = st.radio("Pilih Tema Visual Aplikasi (UI Shell Rendering Match):", ["Dark Cyberpunk Mode (Default)", "Light Standard Mode"])
    if theme_choice == "Light Standard Mode":
        st.info("Pemberitahuan UI Designer: Tema Light dinonaktifkan dalam CSS paksa untuk menjaga integritas Glassmorphism ungu kontras tinggi.")
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown("### 💾 Export Clean Dataset Pipelines")
    st.write("Unduh salinan dataset dari status memori terpusat saat ini ke format berkas lokal pilihan Anda.")
    
    exp_csv, exp_xl = st.columns(2)
    
    with exp_csv:
        csv_buffer = df.to_csv(index=False).encode('utf-8')
        st.download_button(label="📥 Export to CSV Format", data=csv_buffer, file_name="Teen_Mental_Health_Export.csv", mime="text/csv")
        
    with exp_xl:
        xl_io = BytesIO()
        with pd.ExcelWriter(xl_io, engine='openpyxl') as writer:
            df.to_excel(writer, index=False, sheet_name='CleanedData')
        st.download_button(label="📥 Export to Excel Worksheet", data=xl_io.getvalue(), file_name="Teen_Mental_Health_Export.xlsx", mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
    st.markdown('</div>', unsafe_allow_html=True)