# ML-Projects

A collection of beginner-to-intermediate machine learning mini-projects covering **regression**, **classification**, and **Flask-based deployment**. Each sub-project is self-contained with its own dataset, model, README, and `requirements.txt`.

---

## 📂 Project Index

| # | Project | Type | Tech Stack | Description | Folder |
|---|---------|------|-----------|-------------|--------|
| 1 | **House Price Prediction** | Regression | Python, pandas, scikit-learn, seaborn | Predicts US house prices using linear regression on area, bedrooms, bathrooms, and location features | [house-price-prediction/](house-price-prediction/) |
| 2 | **Iris Flower Classifier** | Classification | Python, Flask, scikit-learn, joblib | Decision Tree classifier deployed as a Flask web app; predicts Iris species from sepal/petal measurements | [iris-classifier-flask-app/](iris-classifier-flask-app/) |
| 3 | **Student Score Predictor** | Regression | Python, Flask, scikit-learn, joblib | Linear regression Flask app that predicts a student's exam score from hours studied | [student-score-predictor/](student-score-predictor/) |
| 4 | **Salary Prediction (Glassdoor)** | Regression | Python, pandas, scikit-learn, matplotlib, seaborn | Predicts average salary from years of experience using a cleaned Glassdoor jobs dataset | [salary-prediction-glassdoor/](salary-prediction-glassdoor/) |

> **Note:** A hand-gesture volume control script (`volumehandcontrol.py`, OpenCV/computer-vision) was found during import but excluded from this repo — it belongs in a separate CV/hardware projects repository.

---

## 🚀 How to Use This Repo

Each subfolder is **fully self-contained**:

```
ML-Projects/
├── house-price-prediction/
│   ├── house_pre1.ipynb      # main notebook
│   ├── README.md
│   └── requirements.txt
├── iris-classifier-flask-app/
│   ├── app.py                # Flask entry point
│   ├── train_model.py
│   ├── iris_model.pkl
│   ├── templates/
│   ├── README.md
│   └── requirements.txt
├── student-score-predictor/
│   ├── app.py
│   ├── train_model.py
│   ├── score_model.pkl
│   ├── templates/
│   ├── README.md
│   └── requirements.txt
└── salary-prediction-glassdoor/
    ├── Salary_Prediction.ipynb
    ├── data/sample.csv       # 20-row sample (full data: see README)
    ├── README.md
    └── requirements.txt
```

### General Setup

```bash
# 1. Clone the repo
git clone https://github.com/sukesh-006/Machine_Learning_Projects.git
cd Machine_Learning_Projects

# 2. Navigate to any project
cd iris-classifier-flask-app

# 3. Create and activate a virtual environment (recommended)
python -m venv venv
venv\Scripts\activate      # Windows
# source venv/bin/activate  # macOS/Linux

# 4. Install dependencies
pip install -r requirements.txt

# 5. Run
#   For Flask apps:  python app.py  → visit http://localhost:5000
#   For notebooks:   jupyter notebook <name>.ipynb
```

See each project's individual `README.md` for dataset details, model notes, and specific run instructions.

---

## 🛠️ Tech Stack Overview

- **Language:** Python 3.x
- **ML:** scikit-learn, pandas, NumPy
- **Visualization:** matplotlib, seaborn
- **Deployment:** Flask
- **Model Persistence:** joblib
- **Notebooks:** Jupyter

---

*Built for learning and portfolio purposes. Contributions and feedback welcome!*
