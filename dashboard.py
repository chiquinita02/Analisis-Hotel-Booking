import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

st.title("Dashboard Analisis Pemesanan Hotel")
st.write("Dibuat oleh: Samantha Chiquinita Gultom")
st.write("Dataset: Hotel Booking Demand (City Hotel dan Resort Hotel, Juli 2015 - Agustus 2017)")

@st.cache_data
def baca_data():
    df = pd.read_csv("hotel_bookings.csv")

    df["children"] = df["children"].fillna(0)
    df["country"] = df["country"].fillna("Unknown")
    df["agent"] = df["agent"].fillna(0)
    df = df.drop(columns=["company"])
    df = df.drop_duplicates()
    df = df[df["adr"] >= 0]
    df = df[(df["adults"] + df["children"] + df["babies"]) > 0]

    return df
df = baca_data()

pilihan = st.selectbox("Pilih jenis hotel:", ["Semua", "City Hotel", "Resort Hotel"])

if pilihan != "Semua":
    df = df[df["hotel"] == pilihan]

kolom1, kolom2, kolom3 = st.columns(3)
kolom1.metric("Total Pemesanan", len(df))
kolom2.metric("Pembatalan", str(round(df["is_canceled"].mean() * 100, 1)) + " %")
kolom3.metric("Rata-rata Harga/Malam", round(df["adr"].mean(), 1))

st.subheader("1. Persentase Pembatalan per Jenis Hotel")
batal_per_hotel = df.groupby("hotel")["is_canceled"].mean() * 100

fig1, ax1 = plt.subplots()
ax1.bar(batal_per_hotel.index, batal_per_hotel.values, color="#4285F4")
ax1.set_ylabel("Pembatalan (%)")
st.pyplot(fig1)

st.subheader("2. Jumlah Pemesanan yang Datang per Bulan")
urutan_bulan = ["January", "February", "March", "April", "May", "June",
                "July", "August", "September", "October", "November", "December"]

tamu_datang = df[df["is_canceled"] == 0]
tamu_per_bulan = tamu_datang["arrival_date_month"].value_counts().reindex(urutan_bulan)

fig2, ax2 = plt.subplots(figsize=(10, 4))
ax2.plot(tamu_per_bulan.index, tamu_per_bulan.values, marker="o", color="#34A853")
ax2.set_ylabel("Jumlah Pemesanan")
plt.xticks(rotation=45)
st.pyplot(fig2)

st.subheader("3. Persentase Pembatalan Berdasarkan Lead Time")
batas = [-1, 7, 30, 90, 180, 1000]
nama_kelompok = ["0-7 hari", "8-30 hari", "31-90 hari", "91-180 hari", "> 180 hari"]
df["kelompok_lead_time"] = pd.cut(df["lead_time"], bins=batas, labels=nama_kelompok)
batal_per_kelompok = df.groupby("kelompok_lead_time", observed=True)["is_canceled"].mean() * 100

fig3, ax3 = plt.subplots(figsize=(8, 4))
ax3.bar(batal_per_kelompok.index, batal_per_kelompok.values, color="#EA4335")
ax3.set_ylabel("Pembatalan (%)")
st.pyplot(fig3)

st.subheader("Ringkasan Insight")
st.write("1. Sekitar 27,5% pemesanan dibatalkan. City Hotel (30,1%) lebih sering dibatalkan daripada Resort Hotel (23,5%).")
st.write("2. Hotel paling ramai pada bulan Juli dan Agustus, dan paling sepi pada November sampai Januari.")
st.write("3. Semakin jauh hari tamu memesan, semakin besar kemungkinan pesanan dibatalkan (8,4% untuk 0-7 hari, 39,7% untuk lebih dari 180 hari).")