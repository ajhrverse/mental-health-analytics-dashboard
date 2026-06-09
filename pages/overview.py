import streamlit as st
import pandas as pd

st.set_page_config(page_title="Data Overview - Nebula Mind", page_icon="📋", layout="wide")

st.markdown("""
<style>
.stApp { background: linear-gradient(135deg, #121212 0%, #0B1026 100%); color: #FFFFFF; }
.glass-card { background: rgba(255, 255, 255, 0.03); backdrop-filter: blur(12px); border-radius: 20px; border: 1px solid rgba(108, 99, 255, 0.15); padding: 24px; margin-bottom:20px; }
</style>
""", unsafe_allow_html=True)

st.title("📋 Comprehensive Data Overview")

if 'df' not in st.session_state or st.session_state['df'] is None:
    st.warning("Data tidak tersedia. Silakan upload data terlebih dahulu.")
else:
    df = st.session_state['df']
    
    # Grid info
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown("### 🔍 Dataset Summary Profiles")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Baris", f"{df.shape[0]:,}")
    c2.metric("Total Kolom", str(df.shape[1]))
    c3.metric("Missing Values Total", str(df.isna().sum().sum()))
    c4.metric("Baris Duplikat", str(df.duplicated().sum()))
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Data Types Table
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown("### 🗂️ Schema Structural Dtypes")
    dtype_info = pd.DataFrame({
        'column': df.columns,
        'dtype': [str(t) for t in df.dtypes],
        'non-null': [df[col].notna().sum() for col in df.columns]
    })
    st.table(dtype_info)
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Data Preview 20 Rows
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown("### 👁️ Top 20 Records Matrix Preview")
    st.dataframe(df.head(20), use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Statistical Description
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown("### 📐 Numerical Statistical Summary Descriptions")
    st.dataframe(df.describe(), use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)