# Student Score Predictor — Flask App

A simple linear regression model served via a Flask web app. Enter the number of hours a student studied and get a predicted exam score (0–100).

---

## 📊 Dataset

- **File:** `student_scores.csv` (~188 bytes, committed directly)
- **Source:** Classic "Hours vs Scores" dataset (commonly found on Kaggle)
- **Features:** `Hours` — hours studied per day
- **Target:** `Scores` — exam score (%)
- **Rows:** ~25

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3.x | Language |
| Flask | Web framework |
| scikit-learn | Linear Regression |
| pandas | Data loading |
| joblib | Model serialization |
| NumPy | Array handling |

---

## 🧠 Approach

1. Load `student_scores.csv`
2. Feature: `Hours`, Target: `Scores`
3. Fit `LinearRegression` from scikit-learn
4. Serialize model to `score_model.pkl`
5. Flask app loads `.pkl` and returns prediction for user-supplied hours input

---

## ▶️ How to Run

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. (Optional) Retrain the model — only needed if score_model.pkl is missing
python train_model.py

# 3. Start the Flask app
python app.py
```

Then open **http://localhost:5000** in your browser. Enter hours studied and click **Predict**.

---

## 🗂️ File Structure & Reference Check

```
student-score-predictor/
├── app.py              ← loads score_model.pkl (same dir) ✅
├── train_model.py      ← reads student_scores.csv, saves score_model.pkl ✅
├── score_model.pkl     ← pre-trained model
├── student_scores.csv  ← training dataset
├── templates/
│   ├── base.html       ← base layout ✅
│   ├── index.html      ← input form ✅
│   └── result.html     ← prediction result ✅
├── README.md
└── requirements.txt
```

> **Template check:** `app.py` calls `render_template('index.html')` and `render_template('result.html')` — both exist in `templates/`. ✅  
> **Model check:** `app.py` calls `joblib.load('score_model.pkl')` — file exists in same directory as `app.py`. ✅  
> **Data check:** `train_model.py` reads `'student_scores.csv'` — file exists in same directory. ✅

---

## 🖼️ Screenshots

_Add screenshots of the input form and result page here after running the app._

---

## 📈 Results

Linear regression on ~25 data points. The Hours vs Scores relationship is strongly linear; expect an **R² ≈ 0.95+** on this dataset.
