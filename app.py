# app.py - VERSI PALING AMAN
import streamlit as st
import numpy as np
from PIL import Image
from paddleocr import PaddleOCR
import pyperclip
import time
import warnings
warnings.filterwarnings('ignore')

# Konfigurasi halaman
st.set_page_config(
    page_title="Text Extractor",
    page_icon="🔍",
    layout="wide"
)

st.title("🔍 Text Extractor - Google Lens Sederhana")
st.markdown("Ambil teks dari kamera dan salin ke clipboard")

# Load OCR dengan caching
@st.cache_resource
def load_ocr():
    with st.spinner("🔄 Memuat model OCR..."):
        try:
            # Coba dengan bahasa Indonesia
            ocr = PaddleOCR(lang='id', use_angle_cls=True)
            return ocr
        except:
            # Fallback ke default
            ocr = PaddleOCR()
            return ocr

# Inisialisasi OCR
try:
    ocr = load_ocr()
    st.success("✅ Model siap digunakan")
except Exception as e:
    st.error(f"❌ Gagal load OCR: {str(e)}")
    st.info("Jalankan: pip install paddlepaddle paddleocr")
    st.stop()

# Sidebar
with st.sidebar:
    st.header("⚙️ Pengaturan")
    confidence_threshold = st.slider(
        "Confidence threshold:", 0.0, 1.0, 0.5, 0.05
    )
    st.info("CPU: AMD Athlon Silver | RAM: 10GB")

# Dua kolom
col1, col2 = st.columns(2)

with col1:
    st.subheader("📷 Input Gambar")
    
    # Pilih metode
    method = st.radio("Pilih metode:", ["Kamera", "Upload File"])
    
    image = None
    
    if method == "Kamera":
        img_file = st.camera_input("Ambil foto")
        if img_file:
            image = Image.open(img_file)
    else:
        img_file = st.file_uploader("Upload gambar", type=['png', 'jpg', 'jpeg'])
        if img_file:
            image = Image.open(img_file)
    
    if image:
        st.image(image, caption="Gambar", use_container_width=True)

with col2:
    st.subheader("📝 Hasil Teks")
    
    if image:
        if st.button("🔍 Ekstrak Teks", type="primary"):
            try:
                start = time.time()
                
                # Konversi ke numpy
                img_np = np.array(image)
                
                # OCR Proses
                with st.spinner("Memproses..."):
                    result = ocr.ocr(img_np, cls=True)
                
                # Ambil teks
                extracted = []
                if result and result[0]:
                    for line in result[0]:
                        text = line[1][0]
                        conf = line[1][1]
                        if conf >= confidence_threshold:
                            extracted.append(text)
                
                waktu = time.time() - start
                
                if extracted:
                    teks_hasil = "\n".join(extracted)
                    st.success(f"✅ {len(extracted)} baris teks ditemukan ({waktu:.1f} detik)")
                    st.text_area("Hasil:", teks_hasil, height=300)
                    
                    if st.button("📋 Salin"):
                        pyperclip.copy(teks_hasil)
                        st.toast("Teks disalin!", icon="✅")
                else:
                    st.warning("Tidak ada teks terdeteksi")
                    
            except Exception as e:
                st.error(f"Error: {str(e)}")

st.markdown("---")
st.caption("Tips: Pastikan pencahayaan cukup dan teks terbaca jelas")