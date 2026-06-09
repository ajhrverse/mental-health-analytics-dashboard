import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

st.set_page_config(page_title="Visualization Mod - Nebula Mind", page_icon="🎨", layout="wide")

st.markdown("""
<style>
.stApp { background: linear-gradient(135deg, #121212 0%, #0B1026 100%); color: #FFFFFF; }
.glass-card { background: rgba(255, 255, 255, 0.03); backdrop-filter: blur(12px); border-radius: 20px; border: 1px solid rgba(108, 99, 255, 0.15); padding: 24px; margin-bottom: 20px; }
</style>
""", unsafe_allow_html=True)

st.title("🎨 Advanced Graphical Exploration Sandbox")

if 'df' not in st.session_state or st.session_state['df'] is None:
    st.warning("Data tidak termuat, silakan periksa rute file data asal.")
else:
    df = st.session_state['df']
    
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown("### 🛠️ Plotly Chart Parameter Configuration")
    
    chart_type = st.selectbox("Pilih Jenis Grafik Visualisasi:", [
        "1. Bar Chart", "2. Line Chart", "3. Pie Chart", 
        "4. Histogram", "5. Scatter Plot", "6. Box Plot", "7. Correlation Heatmap"
    ])
    
    all_cols = df.columns.tolist()
    num_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    
    fig = None
    
    if chart_type != "7. Correlation Heatmap":
        col_x, col_y = st.columns(2)
        with col_x:
            x_axis = st.selectbox("Pilih Variabel Sumbu X:", all_cols, index=0)
        with col_y:
            y_axis = st.selectbox("Pilih Variabel Sumbu Y (Opsional / Diperlukan sesuai konteks):", [None] + all_cols, index=0)
            
    if chart_type == "1. Bar Chart":
        fig = px.bar(df, x=x_axis, y=y_axis, template="plotly_dark", color_discrete_sequence=['#6C63FF'])
    elif chart_type == "2. Line Chart":
        fig = px.line(df, x=x_axis, y=y_axis, template="plotly_dark", color_discrete_sequence=['#4B45B3'])
    elif chart_type == "3. Pie Chart":
        fig = px.pie(df, names=x_axis, values=y_axis, template="plotly_dark")
    elif chart_type == "4. Histogram":
        fig = px.histogram(df, x=x_axis, template="plotly_dark", color_discrete_sequence=['#6C63FF'])
    elif chart_type == "5. Scatter Plot":
        if y_axis is None:
            st.error("Scatter Plot memerlukan variabel Sumbu Y.")
        else:
            fig = px.scatter(df, x=x_axis, y=y_axis, template="plotly_dark", color_discrete_sequence=['#6C63FF'])
    elif chart_type == "6. Box Plot":
        fig = px.box(df, x=x_axis, y=y_axis, template="plotly_dark", color_discrete_sequence=['#6C63FF'])
    elif chart_type == "7. Correlation Heatmap":
        if len(num_cols) > 1:
            corr = df[num_cols].corr()
            fig = px.imshow(corr, text_auto='.2f', color_continuous_scale='Purples', template="plotly_dark")
        else:
            st.error("Kolom bertipe data angka numerik tidak cukup.")
            
    if fig is not None:
        fig.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)