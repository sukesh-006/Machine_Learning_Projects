# Salary Prediction (Glassdoor Dataset)

A linear regression notebook that predicts average salary from years of total experience, using a cleaned version of Glassdoor job listing data.

> **Note:** This project was originally stored in a folder mislabeled `ML(Car_prediction)`. The actual content is a salary prediction analysis — renamed to `salary-prediction-glassdoor/` for clarity.

---

## 📊 Dataset

| File | Size | Status |
|------|------|--------|
| `salary_data_cleaned.csv` | ~3 MB | ⚠️ Excluded from git (>5 MB threshold) — see below |
| `glassdoor_jobs.csv` | ~3.8 MB | ⚠️ Excluded from git (>5 MB threshold) — see below |
| `eda_data.csv` | ~3 MB | ⚠️ Excluded from git (>5 MB threshold) — see below |
| `data/sample.csv` | ~2 KB | ✅ 20-row sample committed |

### How to get the full dataset

The data originates from a web-scraped Glassdoor jobs dataset, made available by **Ken Jee** as part of a data science project walkthrough:

- **GitHub:** https://github.com/PlayingNumbers/ds_salary_proj
- **Kaggle:** Search "Glassdoor Data Science Jobs" or "Ken Jee salary dataset"
- **Direct download:** Download `glassdoor_jobs.csv`, then run the cleaning script / notebook steps to reproduce `salary_data_cleaned.csv` and `eda_data.csv`.

Place all three CSVs in this folder (`salary-prediction-glassdoor/`) before running the notebook.

**Key columns used:**
- `total_experience` — years of experience (engineered feature)
- `avg_salary` — average of min/max salary in $K (engineered feature)

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3.x | Language |
| pandas / NumPy | Data loading and feature engineering |
| matplotlib / seaborn | Visualization (scatter plots) |
| scikit-learn | LinearRegression, train_test_split, r2_score |
| Jupyter | Notebook environment |

---

## 🧠 Approach

1. Load `salary_data_cleaned.csv`
2. EDA — scatter plot of Experience vs Salary
3. Feature: `total_experience`, Target: `avg_salary`
4. 80/20 train/test split (`random_state=42`)
5. Fit `LinearRegression`
6. Evaluate with **R² score**
7. Plot Actual vs Predicted salaries
8. Make a sample prediction (e.g., 5 years experience)

---

## ▶️ How to Run

```bash
# 1. Download the full dataset (see above) and place CSVs in this folder

# 2. Install dependencies
pip install -r requirements.txt

# 3. Launch Jupyter
jupyter notebook Salary_Prediction.ipynb
```

---

## 📈 Results / Metrics

> The notebook has not been executed with saved outputs. Run the notebook after placing the full dataset to see:
> - R² score
> - Model slope (salary increment per year of experience)
> - Model intercept
> - Predicted salary for 5 years of experience

---

## 📁 Files

```
salary-prediction-glassdoor/
├── Salary_Prediction.ipynb     # Main notebook
├── data/
│   └── sample.csv              # 20-row sample for reference
├── README.md
└── requirements.txt
```
