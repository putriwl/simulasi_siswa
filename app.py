import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Dashboard Data Simulasi",
    layout="wide"
)

st.title("📊 Dashboard Analisis Data Simulasi Siswa")
st.write("Upload file Excel data simulasi 50 siswa dan 20 soal")

uploaded_file = st.file_uploader(
    "Unggah file Excel data simulasi (50 siswa, 20 soal)",
    type=["xlsx"]
)

if uploaded_file is not None:
    df = pd.read_excel(uploaded_file)
    df = df.apply(pd.to_numeric, errors="coerce")
    df = df.dropna()
    df["Total_Skor"] = df.sum(axis=1)

    col1, col2, col3 = st.columns(3)

    col1.metric("Jumlah Siswa", df.shape[0])
    col2.metric("Jumlah Soal", df.shape[1] - 1)
    col3.metric("Rata-rata Total Skor", round(df["Total_Skor"].mean(), 2))

    st.subheader("📈 Rata-rata Skor per Soal")

    rata_per_soal = df.drop(columns=["Total_Skor"]).mean()

    fig, ax = plt.subplots()
    ax.bar(rata_per_soal.index, rata_per_soal.values)
    ax.set_xlabel("Soal")
    ax.set_ylabel("Rata-rata Skor")
    ax.set_title("Rata-rata Skor per Soal")
    plt.xticks(rotation=45)

    st.pyplot(fig)

    st.subheader("🔍 Korelasi Antar Soal")

    corr = df.drop(columns=["Total_Skor"]).corr()
    st.dataframe(corr)
else:
    st.info("Silakan unggah file Excel untuk memulai analisis.")
