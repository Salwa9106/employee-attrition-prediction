
from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import joblib
from pathlib import Path

# =====================================
# 1. MEMUAT MODEL MACHINE LEARNING
# =====================================

MODEL_PATH = Path(__file__).resolve().parent / "model.joblib"

model = joblib.load(MODEL_PATH)

# =====================================
# 2. MEMBUAT APLIKASI FASTAPI
# =====================================

app = FastAPI(
    title="Employee Attrition Prediction API",
    description="API untuk memprediksi kemungkinan karyawan keluar dari perusahaan",
    version="1.0.0"
)

# =====================================
# 3. FORMAT INPUT DATA KARYAWAN
# =====================================

class EmployeeData(BaseModel):
    Age: int
    BusinessTravel: str
    Department: str
    DistanceFromHome: int
    Gender: str
    JobRole: str
    JobSatisfaction: int
    MaritalStatus: str
    MonthlyIncome: int
    OverTime: str
    WorkLifeBalance: int
    YearsAtCompany: int
    YearsInCurrentRole: int
    YearsSinceLastPromotion: int
    YearsWithCurrManager: int

# =====================================
# 4. ENDPOINT HEALTH
# =====================================

@app.get("/health")
def health():
    return {
        "status": "success",
        "message": "Employee Attrition API berjalan",
        "model_loaded": True
    }

# =====================================
# 5. ENDPOINT PREDIKSI
# =====================================

@app.post("/predict")
def predict(data: EmployeeData):

    # Mengubah input menjadi DataFrame
    input_data = pd.DataFrame([data.model_dump()])

    # Melakukan prediksi
    prediction = model.predict(input_data)[0]

    # Menghitung probabilitas
    probabilities = model.predict_proba(input_data)[0]

    yes_index = list(model.classes_).index("Yes")
    probability_yes = float(probabilities[yes_index])

    # Menentukan keterangan hasil
    if prediction == "Yes":
        result = "Berpotensi Keluar"
    else:
        result = "Tidak Berpotensi Keluar"

    return {
        "status": "success",
        "prediction": str(prediction),
        "result": result,
        "probability_yes": round(probability_yes * 100, 2),
        "probability_no": round((1 - probability_yes) * 100, 2)
    }
