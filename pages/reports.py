import streamlit as st
import pandas as pd
import numpy as np
from io import BytesIO
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

st.set_page_config(page_title="Executive Reports - Nebula Mind", page_icon="📄", layout="wide")

st.markdown("""
<style>
.stApp { background: linear-gradient(135deg, #121212 0%, #0B1026 100%); color: #FFFFFF; }
.glass-card { background: rgba(255, 255, 255, 0.03); backdrop-filter: blur(12px); border-radius: 20px; border: 1px solid rgba(108, 99, 255, 0.15); padding: 24px; }
</style>
""", unsafe_allow_html=True)

st.title("📄 Executive Analytics PDF Report Generator")

if 'df' not in st.session_state or st.session_state['df'] is None:
    st.warning("Data kosong, silakan periksa rute file.")
else:
    df = st.session_state['df']
    
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown("### Generate PDF Official Analytics Summary Document")
    st.write("Tekan tombol di bawah untuk menyusun dokumen PDF berisi ringkasan dataset, tabel statistik, dan analitik.")
    
    if st.button("Generate Executive Report"):
        buffer = BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=letter, rightMargin=40, leftMargin=40, topMargin=40, bottomMargin=40)
        story = []
        styles = getSampleStyleSheet()
        
        # Custom styles elements
        title_style = ParagraphStyle('TitleStyle', parent=styles['Heading1'], fontSize=22, textColor=colors.HexColor('#6C63FF'), spaceAfter=15)
        h2_style = ParagraphStyle('H2Style', parent=styles['Heading2'], fontSize=14, textColor=colors.HexColor('#0B1026'), spaceBefore=12, spaceAfter=8)
        body_style = ParagraphStyle('BodyStyle', parent=styles['Normal'], fontSize=10, textColor=colors.black, spaceAfter=6)
        
        # Build story contents
        story.append(Paragraph("🌌 TEEN MENTAL HEALTH EXECUTIVE ANALYTICS REPORT", title_style))
        story.append(Spacer(1, 10))
        
        story.append(Paragraph("Dataset Summary Overview", h2_style))
        story.append(Paragraph(f"Total Records Extracted: {df.shape[0]} rows", body_style))
        story.append(Paragraph(f"Total Structural Attributes: {df.shape[1]} variables", body_style))
        story.append(Paragraph(f"Missing Blocks: {df.isna().sum().sum()} null values", body_style))
        story.append(Spacer(1, 12))
        
        # Descriptive statistics tabular conversion
        story.append(Paragraph("Statistical Descriptions Matrix", h2_style))
        desc_df = df.describe().reset_index()
        # Transform into matrix format compliant with ReportLab list types
        data_table = [desc_df.columns.tolist()] + desc_df.values.tolist()
        
        # Format numerical table strings rounding
        for idx in range(1, len(data_table)):
            for j in range(1, len(data_table[idx])):
                if isinstance(data_table[idx][j], (int, float)):
                    data_table[idx][j] = f"{data_table[idx][j]:.2f}"
                    
        pdf_table = Table(data_table, colWidths=60)
        pdf_table.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#6C63FF')),
            ('TEXTCOLOR', (0,0), (-1,0), colors.white),
            ('ALIGN', (0,0), (-1,-1), 'CENTER'),
            ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
            ('BOTTOMPADDING', (0,0), (-1,0), 6),
            ('GRID', (0,0), (-1,-1), 0.5, colors.grey),
            ('FONTSIZE', (0,0), (-1,-1), 8)
        ]))
        story.append(pdf_table)
        
        # Build implementation PDF document canvas
        doc.build(story)
        pdf_data = buffer.getvalue()
        
        st.success("🎉 Dokumen PDF Laporan Berhasil Dibuat!")
        st.download_button(label="📥 Download Official PDF Document", data=pdf_data, file_name="Executive_Mental_Health_Report.pdf", mime="application/pdf")
        
    st.markdown('</div>', unsafe_allow_html=True)