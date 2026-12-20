# Analisis Data Pemesanan Hotel (Hotel Booking Demand)

Proyek analisis data sederhana untuk tugas Machine Learning GDGoC Unsri 2026. Di proyek ini saya membersihkan data, melakukan Exploratory Data Analysis (EDA), membuat visualisasi, dan menampilkan hasilnya di dashboard Streamlit.

**Dibuat oleh:** Samantha Chiquinita Gultom (Teknik Informatika, Universitas Sriwijaya)

## Dataset

[Hotel Booking Demand (Kaggle)](https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand): 119.390 data pemesanan dari City Hotel dan Resort Hotel di Portugal, Juli 2015 sampai Agustus 2017.

## Dashboard online:
[https://o6bdhburcbjfwtbfftrb38.streamlit.app/]

## Isi Repository

```
notebook.ipynb        -> proses analisis lengkap
dashboard.py          -> dashboard Streamlit
hotel_bookings.csv    -> dataset
requirements.txt      -> daftar library
README.md             -> penjelasan proyek
```

## Cara Menjalankan

1. Install library yang dibutuhkan:
   ```
   pip install -r requirements.txt
   ```
2. Menjalankan notebook: buka `notebook.ipynb` di Jupyter Notebook, VS Code, atau Google Colab (upload juga file `hotel_bookings.csv`), lalu jalankan semua cell.
3. Menjalankan dashboard:
   ```
   streamlit run dashboard.py
   ```

## Pertanyaan Analisis

1. Hotel mana yang memiliki tingkat pembatalan lebih tinggi?
2. Pada bulan apa hotel paling ramai dikunjungi tamu?
3. Apakah tamu yang memesan jauh-jauh hari lebih sering membatalkan pesanan?

## Ringkasan Insight

1. Sekitar **27,5%** pemesanan dibatalkan. City Hotel (**30,1%**) lebih sering mengalami pembatalan dibandingkan Resort Hotel (**23,5%**).
2. Hotel paling ramai pada **Juli dan Agustus**, dan harga kamar juga paling tinggi di bulan tersebut. Bulan paling sepi adalah **November sampai Januari**.
3. Semakin jauh hari tamu memesan, semakin besar kemungkinan pesanan dibatalkan: **8,4%** untuk 0–7 hari, dan **39,7%** untuk lebih dari 180 hari.

## Screenshot Dashboard

![Dashboard](screenshot_dashboard.png)
