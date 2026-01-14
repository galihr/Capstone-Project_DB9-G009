import pandas as pd
import os
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import mean_absolute_error, mean_squared_error

print("=== RUNNING HYPERPARAMETER TUNING ===")

# =========================
# 1. Load data
# =========================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "Data_Konsumen.csv")

df = pd.read_csv(DATA_PATH, sep=";")
print("Data berhasil dibaca ✅")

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
df = df.dropna(subset=["Harga"])
print("Jumlah data setelah cleaning:", len(df))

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

# =========================
# 6. Hyperparameter tuning
# =========================
param_grid = {
    "n_estimators": [100, 200, 300],
    "max_depth": [None, 10, 20, 30],
    "min_samples_split": [2, 5, 10],
    "min_samples_leaf": [1, 2, 4],
    "max_features": ["auto", "sqrt"]
}

grid_search = GridSearchCV(
    estimator=RandomForestRegressor(random_state=42),
    param_grid=param_grid,
    cv=3,
    scoring="neg_mean_absolute_error",
    n_jobs=-1,
    verbose=1
)

print("Mulai hyperparameter tuning...")
grid_search.fit(X_train, y_train)

print("\n=== BEST PARAMETERS ===")
print(grid_search.best_params_)

# =========================
# 7. Evaluasi model terbaik
# =========================
best_model = grid_search.best_estimator_
y_pred_best = best_model.predict(X_test)

mae_best = mean_absolute_error(y_test, y_pred_best)
mse_best = mean_squared_error(y_test, y_pred_best)
rmse_best = mse_best ** 0.5

print("\n=== HASIL EVALUASI MODEL TERBAIK ===")
print("MAE :", mae_best)
print("RMSE:", rmse_best)
