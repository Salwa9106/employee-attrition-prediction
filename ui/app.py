
from pathlib import Path

import joblib
import pandas as pd
import streamlit as st


# ==================================================
# 1. KONFIGURASI
# ==================================================

st.set_page_config(
    page_title="Employee Attrition Analysis",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="collapsed"
)

MODEL_PATH = (
    Path(__file__).resolve().parent.parent
    / "api"
    / "model.joblib"
)


@st.cache_resource
def load_model():
    """Memuat model Random Forest satu kali."""
    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            f"File model tidak ditemukan: {MODEL_PATH}"
        )
    return joblib.load(MODEL_PATH)


# ==================================================
# 2. DESAIN CSS
# ==================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@600;700&display=swap');

.stApp {
    background: #F5F2E9;
    color: #263D34;
    font-family: 'DM Sans', sans-serif;
}

.block-container {
    max-width: 1350px;
    padding: 2rem 3rem 3rem;
}

#MainMenu, footer {
    visibility: hidden;
}

/* HERO */
.hero {
    position: relative;
    overflow: hidden;
    background: linear-gradient(115deg, #203C34 0%, #345B4B 65%, #557A68 100%);
    padding: 45px 48px;
    border-radius: 22px;
    margin-bottom: 30px;
    box-shadow: 0 12px 35px rgba(32,60,52,.14);
}

.hero:after {
    content: "✦";
    position: absolute;
    right: 65px;
    top: 10px;
    font-size: 125px;
    color: rgba(255,255,255,.09);
}

.hero-kicker {
    color: #C9D9CC;
    font-size: 11px;
    letter-spacing: 3px;
    font-weight: 700;
    margin-bottom: 13px;
}

.hero h1 {
    color: #FFFFFF !important;
    font-family: 'Playfair Display', serif;
    font-size: 37px !important;
    font-weight: 700 !important;
    margin: 0 !important;
    line-height: 1.25;
}

.hero p {
    color: #E0E9E1 !important;
    font-size: 14px;
    margin-top: 13px;
    max-width: 650px;
    line-height: 1.8;
}

.hero-line {
    width: 55px;
    height: 3px;
    background: #D9A88F;
    margin-top: 23px;
    border-radius: 10px;
}

/* INTRO */
.intro-title {
    font-family: 'Playfair Display', serif;
    color: #294B40;
    font-size: 27px;
    font-weight: 700;
    margin-bottom: 5px;
}

.intro-text {
    color: #849187;
    font-size: 13px;
    margin-bottom: 22px;
    line-height: 1.7;
}

/* FORM */
div[data-testid="stForm"] {
    background: #FFFEFA;
    border: 1px solid #E6E5D9;
    border-radius: 20px;
    padding: 30px;
    box-shadow: 0 8px 28px rgba(44,69,55,.045);
}

.form-section {
    background: #F5F6EF;
    border: 1px solid #E7EADF;
    border-radius: 13px;
    padding: 13px 15px;
    margin: 4px 0 18px;
    color: #345B4B;
    font-size: 14px;
    font-weight: 700;
}

label {
    color: #52675C !important;
    font-weight: 600 !important;
    font-size: 13px !important;
}

div[data-testid="stNumberInput"],
div[data-testid="stSelectbox"] {
    margin-bottom: 12px;
}

div[data-testid="stNumberInput"] input {
    background: #FFFEFA;
    border-radius: 9px;
}

div[data-testid="stSelectbox"] div[role="combobox"] {
    border-radius: 9px;
}

/* BUTTON */
div[data-testid="stFormSubmitButton"] button {
    background: linear-gradient(110deg, #294B40, #668B75);
    color: #FFFFFF;
    border: none;
    border-radius: 11px;
    height: 52px;
    font-size: 14px;
    font-weight: 700;
    letter-spacing: .5px;
    transition: all .25s ease;
}

div[data-testid="stFormSubmitButton"] button:hover {
    background: #203C34;
    color: #FFFFFF;
    transform: translateY(-2px);
    box-shadow: 0 6px 16px rgba(32,60,52,.18);
}

/* RESULT */
.result-heading {
    font-family: 'Playfair Display', serif;
    font-size: 27px;
    font-weight: 700;
    color: #294B40;
    margin: 22px 0 15px;
}

.result-panel {
    background: #FFFEFA;
    border: 1px solid #E6E5D9;
    border-radius: 20px;
    padding: 28px;
    box-shadow: 0 8px 28px rgba(44,69,55,.05);
}

.result-status {
    padding: 23px;
    border-radius: 15px;
    margin-bottom: 20px;
}

.status-yes {
    background: #F8EAE3;
    border: 1px solid #E9C9B9;
}

.status-no {
    background: #EAF2EA;
    border: 1px solid #CBDCCB;
}

.status-label {
    color: #77877B;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1.5px;
    margin-bottom: 8px;
}

.status-value {
    color: #294B40;
    font-family: 'Playfair Display', serif;
    font-size: 26px;
    font-weight: 700;
}

.prob-card {
    background: #F5F6EF;
    border: 1px solid #E7EADF;
    border-radius: 15px;
    padding: 20px;
    min-height: 120px;
}

.prob-label {
    color: #78877B;
    font-size: 11px;
    font-weight: 700;
    line-height: 1.6;
    letter-spacing: .5px;
}

.prob-value {
    color: #345B4B;
    font-size: 32px;
    font-weight: 800;
    margin-top: 8px;
}

.result-note {
    color: #879187;
    font-size: 12px;
    line-height: 1.8;
    margin-top: 18px;
    padding: 13px 15px;
    background: #F7F6F0;
    border-radius: 10px;
}

.footer {
    text-align: center;
    color: #9AA49A;
    font-size: 11px;
    padding-top: 35px;
    letter-spacing: .5px;
}
</style>
""", unsafe_allow_html=True)


# ==================================================
# 3. HEADER
# ==================================================

st.markdown("""
<div class="hero">
    <div class="hero-kicker">HUMAN RESOURCE ANALYTICS</div>
    <h1>Employee Attrition<br>Analysis</h1>
    <p>
        Aplikasi untuk memperkirakan kecenderungan karyawan
        meninggalkan perusahaan berdasarkan karakteristik
        dan informasi pekerjaan.
    </p>
    <div class="hero-line"></div>
</div>
""", unsafe_allow_html=True)


# ==================================================
# 4. PILIHAN KATEGORI
# ==================================================

travel_options = {
    "Jarang": "Travel_Rarely",
    "Sering": "Travel_Frequently",
    "Tidak Pernah": "Non-Travel"
}

department_options = {
    "Penjualan": "Sales",
    "Riset dan Pengembangan": "Research & Development",
    "Sumber Daya Manusia": "Human Resources"
}

gender_options = {
    "Laki-laki": "Male",
    "Perempuan": "Female"
}

role_options = {
    "Eksekutif Penjualan": "Sales Executive",
    "Ilmuwan Riset": "Research Scientist",
    "Teknisi Laboratorium": "Laboratory Technician",
    "Direktur Manufaktur": "Manufacturing Director",
    "Perwakilan Kesehatan": "Healthcare Representative",
    "Manajer": "Manager",
    "Perwakilan Penjualan": "Sales Representative",
    "Direktur Riset": "Research Director",
    "Sumber Daya Manusia": "Human Resources"
}

marital_options = {
    "Belum Menikah": "Single",
    "Menikah": "Married",
    "Cerai": "Divorced"
}


# ==================================================
# 5. FORMULIR ANALISIS
# ==================================================

st.markdown(
    '<div class="intro-title">Informasi Karyawan</div>',
    unsafe_allow_html=True
)

st.markdown("""
<div class="intro-text">
    Lengkapi seluruh informasi berikut dengan benar untuk
    memperoleh hasil perkiraan kondisi karyawan.
</div>
""", unsafe_allow_html=True)


with st.form("employee_form"):

    col1, col2, col3 = st.columns(3, gap="large")

    # KOLOM 1
    with col1:

        st.markdown(
            '<div class="form-section">01 &nbsp; Informasi Pribadi</div>',
            unsafe_allow_html=True
        )

        age = st.number_input(
            "Usia (18–60 tahun)",
            min_value=18,
            max_value=60,
            value=30
        )

        gender = st.selectbox(
            "Jenis Kelamin",
            list(gender_options.keys())
        )

        marital = st.selectbox(
            "Status Pernikahan",
            list(marital_options.keys())
        )

        distance = st.number_input(
            "Jarak Rumah ke Kantor (1–29 km)",
            min_value=1,
            max_value=29,
            value=5
        )

    # KOLOM 2
    with col2:

        st.markdown(
            '<div class="form-section">02 &nbsp; Informasi Pekerjaan</div>',
            unsafe_allow_html=True
        )

        department = st.selectbox(
            "Departemen",
            list(department_options.keys())
        )

        role = st.selectbox(
            "Posisi Pekerjaan",
            list(role_options.keys())
        )

        travel = st.selectbox(
            "Frekuensi Perjalanan Dinas",
            list(travel_options.keys())
        )

        income = st.number_input(
            "Pendapatan Bulanan",
            min_value=1009,
            max_value=19999,
            value=5000,
            step=100
        )

        overtime = st.selectbox(
            "Lembur",
            ["Ya", "Tidak"]
        )

    # KOLOM 3
    with col3:

        st.markdown(
            '<div class="form-section">03 &nbsp; Pengalaman dan Kepuasan</div>',
            unsafe_allow_html=True
        )

        satisfaction = st.selectbox(
            "Kepuasan Kerja",
            [
                "1 - Rendah",
                "2 - Sedang",
                "3 - Tinggi",
                "4 - Sangat Tinggi"
            ]
        )

        balance = st.selectbox(
            "Keseimbangan Kehidupan dan Kerja",
            [
                "1 - Buruk",
                "2 - Baik",
                "3 - Lebih Baik",
                "4 - Sangat Baik"
            ]
        )

        years_company = st.number_input(
            "Lama Bekerja di Perusahaan (tahun)",
            min_value=0,
            max_value=40,
            value=5
        )

        years_role = st.number_input(
            "Lama pada Posisi Saat Ini (tahun)",
            min_value=0,
            max_value=years_company,
            value=min(3, years_company)
        )

        years_promotion = st.number_input(
            "Tahun Sejak Promosi Terakhir",
            min_value=0,
            max_value=years_company,
            value=min(1, years_company)
        )

        years_manager = st.number_input(
            "Lama dengan Manajer Saat Ini (tahun)",
            min_value=0,
            max_value=years_company,
            value=min(3, years_company)
        )

    st.divider()

    submitted = st.form_submit_button(
        "✦  ANALISIS DATA KARYAWAN",
        use_container_width=True
    )


# ==================================================
# 6. PROSES PREDIKSI LANGSUNG
# ==================================================

if submitted:

    employee_data = {
        "Age": age,
        "BusinessTravel": travel_options[travel],
        "Department": department_options[department],
        "DistanceFromHome": distance,
        "Gender": gender_options[gender],
        "JobRole": role_options[role],
        "JobSatisfaction": int(satisfaction[0]),
        "MaritalStatus": marital_options[marital],
        "MonthlyIncome": income,
        "OverTime": "Yes" if overtime == "Ya" else "No",
        "WorkLifeBalance": int(balance[0]),
        "YearsAtCompany": years_company,
        "YearsInCurrentRole": years_role,
        "YearsSinceLastPromotion": years_promotion,
        "YearsWithCurrManager": years_manager
    }

    try:

        with st.spinner("Sedang menganalisis informasi karyawan..."):

            model = load_model()

            input_data = pd.DataFrame([employee_data])

            prediction = model.predict(input_data)[0]

            probabilities = model.predict_proba(input_data)[0]

            yes_index = list(model.classes_).index("Yes")
            probability_yes = float(probabilities[yes_index]) * 100
            probability_no = float(probabilities[
                list(model.classes_).index("No")
            ]) * 100

            if prediction == "Yes":
                result_text = "Berpotensi Keluar"
                status_class = "status-yes"
            else:
                result_text = "Tidak Berpotensi Keluar"
                status_class = "status-no"

        st.markdown(
            '<div class="result-heading">Hasil Analisis</div>',
            unsafe_allow_html=True
        )

        st.markdown(f"""
        <div class="result-panel">
            <div class="result-status {status_class}">
                <div class="status-label">HASIL PREDIKSI</div>
                <div class="status-value">{result_text}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        p1, p2 = st.columns(2, gap="medium")

        with p1:
            st.markdown(f"""
            <div class="prob-card">
                <div class="prob-label">
                    PROBABILITAS BERPOTENSI KELUAR
                </div>
                <div class="prob-value">
                    {probability_yes:.2f}%
                </div>
            </div>
            """, unsafe_allow_html=True)

        with p2:
            st.markdown(f"""
            <div class="prob-card">
                <div class="prob-label">
                    PROBABILITAS TIDAK BERPOTENSI KELUAR
                </div>
                <div class="prob-value">
                    {probability_no:.2f}%
                </div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("""
        <div class="result-note">
            <b>Catatan:</b> Hasil ini merupakan estimasi berdasarkan
            karakteristik karyawan yang dimasukkan. Hasil prediksi
            tidak menjamin keputusan aktual karyawan.
        </div>
        """, unsafe_allow_html=True)

    except FileNotFoundError as e:
        st.error(f"File model tidak ditemukan: {e}")

    except Exception as e:
        st.error(f"Terjadi kesalahan saat melakukan prediksi: {e}")


# ==================================================
# 7. FOOTER
# ==================================================

st.markdown("""
<div class="footer">
    EMPLOYEE ATTRITION ANALYSIS &nbsp; • &nbsp; HUMAN RESOURCE
</div>
""", unsafe_allow_html=True)
