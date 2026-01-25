import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st
import os

BASE_DIR = os.path.dirname(__file__)
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

sns.set(style="dark")
st.set_page_config(page_title="Pantau Pangan Dashboard", layout="wide")

# =======================
# LOAD DATA
# =======================

# Data utama (DATA CLEANED)
all_df = pd.read_csv(os.path.join(BASE_DIR, "data_cleaned.csv"))

# Buat kolom tanggal dari Tahun + bulan_num
all_df["bulan_num"] = all_df["bulan_num"].fillna(1)
all_df["tanggal"] = pd.to_datetime(
    all_df["Tahun"].astype(str)
    + "-"
    + all_df["bulan_num"].astype(int).astype(str)
    + "-01"
)

# Data prediksi
pred_df = pd.read_csv(os.path.join(BASE_DIR, "data_with_prediction.csv"))
pred_df["tanggal"] = pd.to_datetime(pred_df["tanggal"])

# =======================
# SIDEBAR
# =======================

with st.sidebar:
    st.image(os.path.join(BASE_DIR, "logo1.jpg"))
    st.title("Pantau Pangan")

    menu = st.radio("Pilih Menu:", ["Data Analysis", "Model Prediction"])

# =======================
# FILTERING
# =======================

if menu == "Data Analysis":
    min_date = all_df["tanggal"].min()
    max_date = all_df["tanggal"].max()

    start_date, end_date = st.sidebar.date_input(
        "Rentang Waktu",
        min_value=min_date,
        max_value=max_date,
        value=[min_date, max_date],
    )

    main_df = all_df[
        (all_df["tanggal"] >= pd.to_datetime(start_date))
        & (all_df["tanggal"] <= pd.to_datetime(end_date))
    ]

else:
    min_date_pred = pred_df["tanggal"].min()
    max_date_pred = pred_df["tanggal"].max()

    start_pred, end_pred = st.sidebar.date_input(
        "Rentang Waktu Prediksi",
        min_value=min_date_pred,
        max_value=max_date_pred,
        value=[min_date_pred, max_date_pred],
    )

    pred_filtered = pred_df[
        (pred_df["tanggal"] >= pd.to_datetime(start_pred))
        & (pred_df["tanggal"] <= pd.to_datetime(end_pred))
    ]

# =======================
# DASHBOARD
# =======================

st.title("📊 Dashboard Prediksi Harga Komoditas")

# =======================
# MENU: DATA ANALYSIS
# =======================

if menu == "Data Analysis":

    st.subheader("📈 Tren Harga Komoditas")
    
    trend_df = (
    main_df
    .groupby("tanggal")["harga_rata_rata"]
    .mean()
    .reset_index()
)
    fig, ax = plt.subplots(figsize=(12, 5))
    ax.plot(trend_df["tanggal"], trend_df["harga_rata_rata"])
    ax.set_title("Tren Harga Rata-rata Provinsi")
    ax.set_xlabel("Tanggal")
    ax.set_ylabel("Harga")
    st.pyplot(fig)


    st.subheader("📊 Rata-rata Harga per Bulan")

    monthly_avg = (
        main_df.groupby("bulan_num")["harga_rata_rata"]
        .mean()
        .sort_index()
    )

    fig, ax = plt.subplots(figsize=(12, 5))
    ax.bar(monthly_avg.index, monthly_avg.values)
    ax.set_xlabel("Bulan")
    ax.set_ylabel("Rata-rata Harga")
    ax.set_title("Rata-rata Harga Komoditas per Bulan")
    st.pyplot(fig)

# =======================
# MENU: MODEL PREDICTION
# =======================

else:

    st.subheader("🤖 Hasil Prediksi Model")

    # === METRICS ===
    mae = mean_absolute_error(
        pred_filtered["harga_rata_rata"],
        pred_filtered["prediksi_harga"]
    )
    rmse = mean_squared_error(
        pred_filtered["harga_rata_rata"],
        pred_filtered["prediksi_harga"]
    ) ** 0.5
    r2 = r2_score(
        pred_filtered["harga_rata_rata"],
        pred_filtered["prediksi_harga"]
    )

    col1, col2, col3 = st.columns(3)
    col1.metric("MAE", f"{mae:,.2f}")
    col2.metric("RMSE", f"{rmse:,.2f}")
    col3.metric("R²", f"{r2:.4f}")

    # === TABLE ===
    st.subheader("📋 Tabel Aktual vs Prediksi")
    st.dataframe(
        pred_filtered[
            ["tanggal", "harga_rata_rata", "prediksi_harga"]
        ],
        use_container_width=True,
    )

    # === PLOT ===
    st.subheader("📉 Grafik Aktual vs Prediksi")

    trend_pred = (
    pred_filtered
    .groupby("tanggal")[["harga_rata_rata", "prediksi_harga"]]
    .mean()
    .reset_index()
)
    fig, ax = plt.subplots(figsize=(12, 5))
    ax.plot(trend_pred["tanggal"], trend_pred["harga_rata_rata"], label="Aktual")
    ax.plot(trend_pred["tanggal"], trend_pred["prediksi_harga"], label="Prediksi")
    ax.set_title("Perbandingan Aktual vs Prediksi (Rata-rata Provinsi)")
    ax.set_xlabel("Tanggal")
    ax.set_ylabel("Harga")
    ax.legend()
    st.pyplot(fig)


    # === RESIDUAL ===
    st.subheader("📌 Residual (Error)")

    pred_filtered = pred_filtered.copy()
    pred_filtered["error"] = (
    pred_filtered["harga_rata_rata"]
    - pred_filtered["prediksi_harga"]
)

    fig, ax = plt.subplots(figsize=(12, 5))
    ax.plot(pred_filtered["tanggal"], pred_filtered["error"])
    ax.axhline(0, color="red", linestyle="--")
    ax.set_title("Residual Plot")
    st.pyplot(fig)
