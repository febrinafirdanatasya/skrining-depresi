import streamlit as st
import pandas as pd
import numpy as np
import joblib

# Konfigurasi Halaman
st.set_page_config(page_title="Early Depression Screening System", layout="wide", page_icon="🧠")

# Load model yang sudah dilatih
@st.cache_resource
def load_model():
    return joblib.load("model_skenario2.joblib")

try:
    model = load_model()
except Exception as e:
    st.error(f"Gagal memuat model! Pastikan file 'model_skenario2.joblib' berada di direktori yang sama. Error: {e}")
    st.stop()

# Judul Utama Aplikasi
st.title("🧠 Sistem Skrining Awal Risiko Depresi Mahasiswa")
st.markdown("""
*Sistem ini dirancang untuk mendeteksi dini indikasi risiko depresi pada mahasiswa berdasarkan pola perilaku, sosial, dan akademik.*  
⚠️ **PENTING: Aplikasi ini hanya berfungsi sebagai alat bantu skrining awal preventif untuk konselor kampus, bukan instrumen diagnosis medis/psikologis klinis.**
""")

tab1, tab2 = st.tabs(["🔍 Deteksi Individu", "📂 Deteksi Batch (Unggah CSV)"])

with tab1:
    st.header("Pemeriksaan Mandiri / Input Manual")
    st.write("Silakan isi informasi mahasiswa di bawah ini:")
    
    # Membagi form menjadi 3 kolom agar rapi
    col1, col2, col3 = st.columns(3)
    
    with col1:
        gender = st.selectbox("Jenis Kelamin", ['Female', 'Male'])
        age = st.slider("Usia (Tahun)", min_value=17, max_value=60, value=22)
        city = st.selectbox("Kota Domisili", ['3.0', 'Agra', 'Ahmedabad', 'Bangalore', 'Bhavna', 'Bhopal', 'Chennai', 'City', 'Delhi', 'Faridabad', 'Gaurav', 'Ghaziabad', 'Harsh', 'Harsha', 'Hyderabad', 'Indore', 'Jaipur', 'Kalyan', 'Kanpur', 'Khaziabad', 'Kibara', 'Kolkata', 'Less Delhi', 'Less than 5 Kalyan', 'Lucknow', 'Ludhiana', 'M.Com', 'M.Tech', 'ME', 'Meerut', 'Mihir', 'Mira', 'Mumbai', 'Nagpur', 'Nalini', 'Nalyan', 'Nandini', 'Nashik', 'Patna', 'Pune', 'Rajkot', 'Rashi', 'Reyansh', 'Saanvi', 'Srinagar', 'Surat', 'Thane', 'Vaanya', 'Vadodara', 'Varanasi', 'Vasai-Virar', 'Visakhapatnam'])
        degree = st.selectbox("Gelar / Program Studi", ['B.Arch', 'B.Com', 'B.Ed', 'B.Pharm', 'B.Tech', 'BA', 'BBA', 'BCA', 'BE', 'BHM', 'BSc', 'Class 12', 'LLB', 'LLM', 'M.Com', 'M.Ed', 'M.Pharm', 'M.Tech', 'MA', 'MBA', 'MBBS', 'MCA', 'MD', 'ME', 'MHM', 'MSc', 'Others', 'PhD'])
        
    with col2:
        academic_pressure = st.slider("Tingkat Tekanan Akademik (0-5)", min_value=0, max_value=5, value=3)
        cgpa = st.slider("IPK (CGPA)", min_value=0.0, max_value=10.0, value=7.5, step=0.1)
        study_satisfaction = st.slider("Kepuasan Studi (0-5)", min_value=0, max_value=5, value=3)
        study_hours = st.slider("Durasi Belajar per Hari (Jam)", min_value=0, max_value=12, value=6)
        
    with col3:
        sleep_duration = st.selectbox("Durasi Tidur Malam", ['5-6 hours', '7-8 hours', 'Less than 5 hours', 'More than 8 hours', 'Others'])
        dietary_habits = st.selectbox("Pola Konsumsi / Diet", ['Healthy', 'Moderate', 'Others', 'Unhealthy'])
        financial_stress = st.slider("Tingkat Stress Finansial (0-5)", min_value=0, max_value=5, value=3)
        family_history = st.selectbox("Riwayat Gangguan Mental Keluarga", ['No', 'Yes'])

    # Membuat DataFrame input baru
    input_data = pd.DataFrame([{
        'Gender': gender,
        'Age': float(age),
        'City': city,
        'Academic Pressure': float(academic_pressure),
        'CGPA': float(cgpa),
        'Study Satisfaction': float(study_satisfaction),
        'Sleep Duration': sleep_duration,
        'Dietary Habits': dietary_habits,
        'Degree': degree,
        'Work/Study Hours': float(study_hours),
        'Financial Stress': float(financial_stress),
        'Family History of Mental Illness': family_history
    }])

    # Tombol Analisis
    if st.button("Mulai Prediksi Risiko", type="primary"):
        # Lakukan prediksi risiko
        prob = model.predict_proba(input_data)[0][1]
        prediction = 1 if prob >= 0.5 else 0
        
        st.subheader("Hasil Pemeriksaan:")
        st.write(f"**Peluang Risiko Depresi:** {prob * 100:.2f}%")
        
        if prediction == 1:
            st.error("🚨 Status: BERISIKO (Terindikasi Depresi)")
            st.markdown("""
            ### 🩺 **Rekomendasi Tindakan untuk Konselor:**
            1. **Pendekatan Proaktif**: Hubungi mahasiswa bersangkutan secara personal melalui jalur informal yang bersahabat.
            2. **Konseling Terbuka**: Jadwalkan sesi diskusi privat untuk mendengarkan keluhan terkait beban akademik atau kendala finansial.
            3. **Evaluasi Keamanan**: Pastikan kenyamanan psikis mahasiswa dan ajak mereka merumuskan batas porsi belajar yang lebih seimbang.
            """)
        else:
            st.success("✅ Status: NORMAL (Risiko Depresi Rendah)")
            st.markdown("""
            ### 💡 **Rekomendasi Tindakan untuk Konselor:**
            1. **Edukasi Preventif**: Berikan literatur umum mengenai manajemen stres agar ketahanan mental mahasiswa tetap terjaga.
            2. **Apresiasi**: Dorong mahasiswa untuk mempertahankan kebiasaan belajar dan pola istirahat yang sehat.
            """)

with tab2:
    st.header("Saringan Massal / Batch Processing")
    st.write("Unggah file laporan berformat CSV yang berisi data mahasiswa untuk memproses skrining massal secara otomatis.")
    
    uploaded_file = st.file_uploader("Pilih File CSV", type=["csv"])
    
    if uploaded_file is not None:
        try:
            df_batch = pd.read_csv(uploaded_file)
            # Saring kolom yang sesuai kebutuhan model saja
            required_cols = ['Gender', 'Age', 'City', 'Academic Pressure', 'CGPA', 'Study Satisfaction', 
                             'Sleep Duration', 'Dietary Habits', 'Degree', 'Work/Study Hours', 
                             'Financial Stress', 'Family History of Mental Illness']
            
            # Cek kesesuaian kolom
            missing = [c for c in required_cols if c not in df_batch.columns]
            if missing:
                st.error(f"File CSV tidak lengkap. Kolom berikut hilang: {missing}")
            else:
                # Ambil subset data yang dibutuhkan
                X_batch = df_batch[required_cols].copy()
                
                # Prediksi
                probs = model.predict_proba(X_batch)[:, 1]
                predictions = np.where(probs >= 0.5, "Berisiko", "Normal")
                
                # Gabungkan hasil ke DataFrame
                df_batch['Peluang Risiko'] = probs
                df_batch['Status Prediksi'] = predictions
                
                # Ringkasan Statistik
                total = len(df_batch)
                berisiko_cnt = (predictions == "Berisiko").sum()
                normal_cnt = total - berisiko_cnt
                
                c1, c2, c3 = st.columns(3)
                c1.metric("Total Mahasiswa Diproses", f"{total} orang")
                c2.metric("Terindikasi Berisiko", f"{berisiko_cnt} orang", delta=f"{(berisiko_cnt/total)*100:.1f}%", delta_color="inverse")
                c3.metric("Kondisi Normal", f"{normal_cnt} orang", delta=f"{(normal_cnt/total)*100:.1f}%")
                
                st.subheader("Pratinjau Hasil Prediksi:")
                st.dataframe(df_batch[['id', 'Gender', 'Age', 'Peluang Risiko', 'Status Prediksi']].head(10) if 'id' in df_batch.columns else df_batch.head(10))
                
                # Tombol Download
                csv_data = df_batch.to_csv(index=False).encode('utf-8')
                st.download_button(
                    label="Unduh Laporan Lengkap (.CSV)",
                    data=csv_data,
                    file_name="laporan_skrining_depresi_mahasiswa.csv",
                    mime="text/csv",
                    type="secondary"
                )
        except Exception as e:
            st.error(f"Terjadi kesalahan saat memproses file CSV: {e}")
