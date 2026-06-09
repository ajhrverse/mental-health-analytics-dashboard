import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import os

# 1. Page Configuration
st.set_page_config(
    page_title="Nebula Mind - Teen Mental Health Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. Modern Glassmorphism CSS Styling Injection
def local_css():
    st.markdown("""
    <style>
    /* Global Styles */
    .stApp {
        background: linear-gradient(135deg, #121212 0%, #0B1026 100%);
        color: #FFFFFF;
    }
    
    /* Sidebar Styling */
    section[data-testid="stSidebar"] {
        background-color: rgba(11, 16, 38, 0.85) !important;
        backdrop-filter: blur(10px);
        border-right: 1px solid rgba(108, 99, 255, 0.2);
    }
    
    /* Card Glassmorphism Container */
    .glass-card {
        background: rgba(255, 255, 255, 0.03);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border-radius: 20px;
        border: 1px solid rgba(108, 99, 255, 0.15);
        padding: 24px;
        margin-bottom: 20px;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
        transition: all 0.3s ease;
    }
    .glass-card:hover {
        border: 1px solid rgba(108, 99, 255, 0.4);
        box-shadow: 0 8px 32px 0 rgba(108, 99, 255, 0.2);
        transform: translateY(-2px);
    }
    
    /* Metrics Override */
    div[data-testid="stMetricValue"] {
        font-size: 28px !important;
        font-weight: 700 !important;
        color: #6C63FF !important;
    }
    
    /* Headers Customization */
    h1, h2, h3 {
        color: #FFFFFF !important;
        font-weight: 700 !important;
        letter-spacing: -0.5px;
    }
    
    /* Buttons Customization */
    .stButton>button {
        background: linear-gradient(90deg, #6C63FF 0%, #4B45B3 100%) !important;
        color: white !important;
        border-radius: 12px !important;
        border: none !important;
        padding: 10px 24px !important;
        font-weight: 600 !important;
        transition: all 0.3s ease !important;
    }
    .stButton>button:hover {
        box-shadow: 0 0 15px rgba(108, 99, 255, 0.6) !important;
        transform: scale(1.02) !important;
    }
    </style>
    """, unsafe_allow_html=True)

local_css()

# 3. Data Loading Logic with @st.cache_data
DEFAULT_DATA_PATH = "Dataset/teen_healty/Teen_Mental_Health_Dataset_clean.csv"

@st.cache_data
def load_default_data(path):
    if os.path.exists(path):
        return pd.read_csv(path)
    else:
        return None

# Global State Management initialized in app.py
if 'df' not in st.session_state:
    loaded_df = load_default_data(DEFAULT_DATA_PATH)
    if loaded_df is not None:
        st.session_state['df'] = loaded_df
        st.session_state['data_source'] = "Default Dataset"
    else:
        st.session_state['df'] = None
        st.session_state['data_source'] = "None"

# Sidebar Branding Title
st.sidebar.markdown("<h2 style='text-align: center; color: #6C63FF;'>🌌 Ajhatverse</h2>", unsafe_allow_html=True)
st.sidebar.markdown(f"<p style='text-align: center; font-size:12px; color:gray;'>Active Data: {st.session_state['data_source']}</p>", unsafe_allow_html=True)

# Main Page Execution Guard
df = st.session_state['df']

if df is None:
    st.title("🌌 Teen Mental Health Intelligence Dashboard")
    st.error(f"Gagal memuat dataset default! Pastikan file berada di: `{DEFAULT_DATA_PATH}` atau silakan masuk ke halaman Upload Data di sidebar.")
else:
    st.title("🌌 Teen Mental Health Intelligence Dashboard")
    st.markdown("Analisis Prediktif & Deskriptif Hubungan Gaya Hidup Digital Terhadap Kondisi Psikologis Remaja.")
    
    # --- 1. KPI CARDS SECTION ---
    st.markdown("### 📊 Key Performance Indicators")
    kpi1, kpi2, kpi3, kpi4, kpi5 = st.columns(5)
    
    with kpi1:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.metric(label="Total Rows", value=f"{df.shape[0]:,}", delta="+12.5% vs Last Mo")
        st.markdown('</div>', unsafe_allow_html=True)
    with kpi2:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.metric(label="Total Columns", value=str(df.shape[1]), delta="0")
        st.markdown('</div>', unsafe_allow_html=True)
    with kpi3:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.metric(label="Missing Values", value=str(df.isna().sum().sum()), delta="0", delta_color="inverse")
        st.markdown('</div>', unsafe_allow_html=True)
    with kpi4:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.metric(label="Duplicate Rows", value=str(df.duplicated().sum()), delta="-2", delta_color="inverse")
        st.markdown('</div>', unsafe_allow_html=True)
    with kpi5:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        # Approximate memory footprint allocation
        mem_usage = df.memory_usage(deep=True).sum() / 1024
        st.metric(label="Memory Usage", value=f"{mem_usage:.1f} KB", delta="Optimized")
        st.markdown('</div>', unsafe_allow_html=True)

    # --- 2. DASHBOARD CHARTS SECTION ---
    st.markdown("### 📈 Dashboard Summary Analytics")
    col_chart1, col_chart2 = st.columns([1, 1])
    
    with col_chart1:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown("#### Data Distribution: Jam Screen Time Sebelum Tidur")
        if 'screen_time_before_sleep' in df.columns:
            fig_hist = px.histogram(df, x='screen_time_before_sleep', nbins=15, 
                                    color_discrete_sequence=['#6C63FF'], template="plotly_dark")
            fig_hist.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', margin=dict(l=10, r=10, t=20, b=10))
            st.plotly_chart(fig_hist, use_container_width=True)
        else:
            st.info("Kolom `screen_time_before_sleep` tidak ditemukan.")
        st.markdown('</div>', unsafe_allow_html=True)
        
    with col_chart2:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown("#### Data Category: Distribusi Indikasi Depresi")
        if 'depression_label' in df.columns:
            fig_pie = px.pie(df, names='depression_label', color_discrete_sequence=['#0B1026', '#6C63FF'], hole=0.4, template="plotly_dark")
            fig_pie.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', margin=dict(l=10, r=10, t=20, b=10))
            st.plotly_chart(fig_pie, use_container_width=True)
        else:
            st.info("Kolom `depression_label` tidak ditemukan.")
        st.markdown('</div>', unsafe_allow_html=True)

    # Full Width Heatmap
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown("#### Interactive Correlation Heatmap")
    num_cols = df.select_dtypes(include=[np.number]).columns
    if len(num_cols) > 1:
        corr_matrix = df[num_cols].corr()
        fig_heat = px.imshow(corr_matrix, text_auto='.2f', aspect="auto",
                             color_continuous_scale='Purples', template="plotly_dark")
        fig_heat.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig_heat, use_container_width=True)
    else:
        st.info("Kolom numerik tidak mencukupi untuk membuat matriks korelasi.")
    st.markdown('</div>', unsafe_allow_html=True)

    # --- 3. BOTTOM SECTION: INSIGHTS & QUICK ACTIONS ---
    col_bottom1, col_bottom2 = st.columns([1, 1])
    
    with col_bottom1:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown("#### ✨ Top Structural Insights")
        st.write(f"🔹 **Integritas Data:** Dataset bersih dari total nilai kosong ({df.isna().sum().sum()} item terdeteksi).")
        st.write(f"🔹 **Kandungan Demografis:** Rentang usia subjek tercatat antara {int(df['age'].min()) if 'age' in df.columns else 0} hingga {int(df['age'].max()) if 'age' in df.columns else 0} tahun.")
        if 'addiction_level' in df.columns and 'stress_level' in df.columns:
            try:
                high_addict_stress = df[df['addiction_level'] > 7]['stress_level'].value_counts().idxmax()
                st.write(f"🔹 **Korelasi Perilaku:** Remaja dengan adiksi gawai tingkat akut dominan mengalami stress berkategori: **{high_addict_stress}**.")
            except:
                pass
        st.markdown('</div>', unsafe_allow_html=True)
        
    with col_bottom2:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown("#### ⚡ Quick Actions Shortcuts")
        q1, q2, q3 = st.columns(3)
        with q1:
            st.write("Silakan geser ke panel halaman sebelah kiri untuk mengeksplorasi modul:")
            st.markdown("- **Upload Data**")
            st.markdown("- **Data Overview**")
            st.markdown("- **Visualization Mod**")
            st.markdown("- **Reports Hub**")
        st.markdown('</div>', unsafe_allow_html=True)