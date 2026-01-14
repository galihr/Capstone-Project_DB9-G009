import pandas as pd
import os

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import mean_absolute_error, mean_squared_error

print("=== RUNNING BASELINE MODEL ===")

# =========================
# 1. Load data
# =========================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "Data_Konsumen.csv")

print("BASE_DIR:", BASE_DIR)
print("FILES:", os.listdir(BASE_DIR))

df = pd.read_csv(DATA_PATH, sep=";")
print("Data berhasil dibaca ✅")
print(df.head())

# =========================
# 2. Bersihkan kolom Harga 
# =========================
df["Harga"] = (
    df["Harga"]
    .astype(str)
    .str.replace("Rp", "", regex=False)
    .str.replace(".", "", regex=False)
    .str.replace(",", "", regex=False)
    .str.strip()
)

df["Harga"] = pd.to_numeric(df["Harga"], errors="coerce")

# BUANG YANG RUSAK
df = df.dropna(subset=["Harga"])

print("Jumlah data setelah cleaning:", len(df))
print(df["Harga"].head())

# =========================
# 3. Fitur & target
# =========================
TARGET = "Harga"
X = df.drop(columns=[TARGET])
y = df[TARGET]

# =========================
# 4. Encoding kategori
# =========================
for col in X.columns:
    if X[col].dtype == "object":
        X[col] = LabelEncoder().fit_transform(X[col])

# =========================
# 5. Split data
# =========================
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("Train shape:", X_train.shape)

# =========================
# 6. Model
# =========================
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# =========================
# 7. Evaluasi
# =========================
y_pred = model.predict(X_test)

mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
rmse = mse ** 0.5


print("\n=== HASIL EVALUASI ===")
print("MAE :", mae)
print("RMSE:", rmse)
