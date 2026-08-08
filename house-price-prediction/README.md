# House Price Prediction

A linear regression notebook that predicts US house prices using features like area, number of bedrooms/bathrooms, and location-level attributes.

---

## 📊 Dataset

- **File:** `USA Housing Dataset.csv`
- **Source:** Commonly used teaching dataset (Kaggle / simulated US housing data)
- **Size:** ~470 KB (~5,000 rows)
- **Features:** `Avg. Area Income`, `Avg. Area House Age`, `Avg. Area Number of Rooms`, `Avg. Area Number of Bedrooms`, `Area Population`, `Price`, `Address`

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3.x | Language |
| pandas | Data loading & EDA |
| NumPy | Numerical operations |
| matplotlib / seaborn | Visualization |
| scikit-learn | Linear Regression, train/test split, metrics |

---

## 🧠 Approach

1. Load the dataset and inspect for nulls / dtypes
2. Exploratory Data Analysis — distribution plots, correlation heatmap
3. Feature selection (numeric columns only)
4. Train/test split (80/20)
5. Fit `LinearRegression` from scikit-learn
6. Evaluate with **MSE** and **R² score**

---

## ▶️ How to Run

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Launch Jupyter
jupyter notebook house_pre1.ipynb
```

> The notebook reads `USA Housing Dataset.csv` from the **same folder** — make sure both files are together.

---

## 📈 Results / Metrics

> The notebook cells have not been executed and saved with outputs yet. Run the notebook to see MSE and R² results.

---

## 📁 Files

```
house-price-prediction/
├── house_pre1.ipynb          # Main notebook
├── USA Housing Dataset.csv   # Dataset (~470 KB — committed as-is)
├── README.md
└── requirements.txt
```
