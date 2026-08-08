# 🤖 Beginner Machine Learning Projects

> A curated collection of beginner-level Machine Learning projects built while learning the fundamentals of ML, data science, and Python-based web deployment.

---

## 👋 About This Repository

This repository documents my learning journey into **Machine Learning** and **Artificial Intelligence**. Each project here was built from scratch as a beginner, focusing on understanding core ML concepts — from data preprocessing and model training to deploying predictions via simple web apps.

These projects cover a range of classic ML problems: **regression**, **classification**, **data exploration**, and even **computer vision**. They use widely-used Python libraries like `scikit-learn`, `pandas`, `Flask`, and `OpenCV`.

> ⚠️ **Note:** These are beginner-level learning projects. The focus is on understanding concepts, not production-grade code quality.

---

## 📁 Project Structure

```
ml projects/
│
├── 📂 ML (iris)/                  → Iris Flower Classification (Flask Web App)
├── 📂 ML (student)/               → Student Score Predictor (Flask Web App)
├── 📂 ML (house prediction)/      → USA House Price Prediction (Notebook)
├── 📂 ML(Car_prediction)/         → Data Science Salary Prediction (Notebook)
└── 📂 New folder/                 → Volume Hand Control (Computer Vision)
```

---

## 🌸 Project 1 — Iris Flower Classification

**📂 Folder:** `ML (iris)/`

### 🔍 What It Does
Classifies an iris flower into one of three species — **Setosa**, **Versicolor**, or **Virginica** — based on four physical measurements (sepal length, sepal width, petal length, petal width).

### 🧠 ML Concepts Learned
- **Classification** problem
- **Decision Tree Classifier** from `scikit-learn`
- Loading and using the built-in **Iris dataset**
- Saving and loading a trained model using **`joblib`** (`.pkl` file)

### 🌐 Web App
A **Flask** web application that takes flower measurements as input and returns the predicted species.

| File | Purpose |
|------|---------|
| `train_model.py` | Trains the Decision Tree model and saves it as `iris_model.pkl` |
| `app.py` | Flask web server that loads the model and serves predictions |
| `iris_model.pkl` | Saved trained model |
| `iris.data` / `bezdekIris.data` | Raw Iris dataset files |
| `templates/` | HTML templates for the web UI |

### 🛠️ Tech Stack
`Python` · `scikit-learn` · `pandas` · `Flask` · `joblib` · `NumPy`

### ▶️ How to Run
```bash
cd "ML (iris)"
python train_model.py      # Train and save the model
python app.py              # Start the Flask web app
# Open http://127.0.0.1:5000 in your browser
```

---

## 📚 Project 2 — Student Score Predictor

**📂 Folder:** `ML (student)/`

### 🔍 What It Does
Predicts a student's **exam score** based on the number of **hours studied**. A simple but powerful demonstration of how linear relationships can be modeled with ML.

### 🧠 ML Concepts Learned
- **Regression** problem
- **Linear Regression** using `scikit-learn`
- Reading data from a **CSV file** with `pandas`
- Understanding the relationship between a single feature and a target variable

### 🌐 Web App
A **Flask** web application where you input the number of study hours and receive a predicted score.

| File | Purpose |
|------|---------|
| `train_model.py` | Trains a Linear Regression model on `student_scores.csv` |
| `app.py` | Flask web server for serving score predictions |
| `score_model.pkl` | Saved trained model |
| `student_scores.csv` | Dataset with hours studied vs. exam scores |
| `templates/` | HTML templates for the web UI |

### 🛠️ Tech Stack
`Python` · `scikit-learn` · `pandas` · `Flask` · `joblib` · `NumPy`

### ▶️ How to Run
```bash
cd "ML (student)"
python train_model.py      # Train and save the model
python app.py              # Start the Flask web app
# Open http://127.0.0.1:5000 in your browser
```

---

## 🏠 Project 3 — USA House Price Prediction

**📂 Folder:** `ML (house prediction)/`

### 🔍 What It Does
Predicts **house prices** across the USA based on features like average area income, house age, number of rooms, number of bedrooms, and population.

### 🧠 ML Concepts Learned
- **Regression** on a real-world style dataset
- Exploring and understanding **multi-feature datasets**
- Working with **large CSV files** (460 KB+)
- Using **Jupyter Notebooks** (`.ipynb`) for exploratory analysis

### 📓 Notebook
Implemented in a **Jupyter Notebook** (`house_pre1.ipynb`) for step-by-step analysis and visualization.

| File | Purpose |
|------|---------|
| `house_pre1.ipynb` | Jupyter Notebook with the full analysis and model |
| `USA Housing Dataset.csv` | Dataset with US housing features and prices |

### 🛠️ Tech Stack
`Python` · `scikit-learn` · `pandas` · `Jupyter Notebook`

### ▶️ How to Run
```bash
cd "ML (house prediction)"
jupyter notebook house_pre1.ipynb
```

---

## 💼 Project 4 — Data Science Salary Prediction

**📂 Folder:** `ML(Car_prediction)/`

### 🔍 What It Does
Analyzes and predicts **Data Science job salaries** using a real-world Glassdoor job dataset. Performs **Exploratory Data Analysis (EDA)** followed by building a salary prediction model.

### 🧠 ML Concepts Learned
- **Exploratory Data Analysis (EDA)** — understanding data before modeling
- Working with **messy real-world data** (3 MB+ raw CSV)
- **Data cleaning** — creating a cleaned dataset from raw data
- Building prediction models on job market data

| File | Purpose |
|------|---------|
| `Salary_Prediction.ipynb` | Jupyter Notebook with EDA and salary prediction |
| `glassdoor_jobs.csv` | Raw Glassdoor job listings dataset |
| `salary_data_cleaned.csv` | Cleaned version of the dataset |
| `eda_data.csv` | Processed data used during EDA |

### 🛠️ Tech Stack
`Python` · `scikit-learn` · `pandas` · `Jupyter Notebook`

### ▶️ How to Run
```bash
cd "ML(Car_prediction)"
jupyter notebook Salary_Prediction.ipynb
```

---

## 🖐️ Project 5 — Volume Hand Control (Computer Vision)

**📂 Folder:** `New folder/`

### 🔍 What It Does
An early experiment in **Computer Vision** using **OpenCV** to capture real-time webcam video. This is the starting foundation for a hand-gesture-based volume control system.

### 🧠 ML/CV Concepts Learned
- Working with **OpenCV** (`cv2`) for real-time camera input
- Capturing and displaying **live webcam feed**
- Basics of **Computer Vision pipelines**

| File | Purpose |
|------|---------|
| `volumehandcontrol.py` | Script that opens webcam and displays the live feed |

### 🛠️ Tech Stack
`Python` · `OpenCV (cv2)` · `NumPy`

### ▶️ How to Run
```bash
cd "New folder"
python volumehandcontrol.py
# A webcam window will open — press Q to quit
```

> 💡 Make sure a webcam is connected. The script uses camera index `1` — change to `0` if your default camera is not detected.

---

## 🧰 Technologies Used

| Library / Tool | Purpose |
|----------------|---------|
| `Python 3.x` | Core programming language |
| `scikit-learn` | ML algorithms (Linear Regression, Decision Tree) |
| `pandas` | Data loading, manipulation, and preprocessing |
| `NumPy` | Numerical computing |
| `Flask` | Web framework for deploying ML models |
| `joblib` | Saving and loading trained ML models (`.pkl`) |
| `Jupyter Notebook` | Interactive data analysis and model exploration |
| `OpenCV (cv2)` | Real-time computer vision and webcam access |

---

## 📈 Skills Demonstrated

- ✅ **Supervised Learning** — Regression (Linear Regression) and Classification (Decision Tree)
- ✅ **Model Persistence** — Saving/loading models with `joblib`
- ✅ **Web Deployment** — Serving ML predictions via Flask
- ✅ **Data Analysis** — EDA with pandas on real-world datasets
- ✅ **Computer Vision** — Real-time webcam processing with OpenCV
- ✅ **End-to-End ML Pipeline** — Data → Train → Save → Deploy

---

## 🚀 Getting Started

### Prerequisites
Make sure you have Python installed. Then install the required libraries:

```bash
pip install scikit-learn pandas numpy flask joblib opencv-python jupyter
```

### Clone This Repository
```bash
git clone https://github.com/your-username/ml-beginner-projects.git
cd ml-beginner-projects
```

Then navigate into any project folder and follow the **How to Run** instructions above.

---

## 🙋 About Me

I'm a beginner on my journey to becoming a Machine Learning engineer. These projects represent my first hands-on experience building, training, and deploying ML models. Each one helped me understand something new — from the math behind linear regression to serving predictions on the web.

---

## 📌 Future Plans

- [ ] Add proper `requirements.txt` files to each project
- [ ] Improve model accuracy with feature engineering and hyperparameter tuning
- [ ] Add visualizations (matplotlib/seaborn) to all notebook projects
- [ ] Complete the Hand Volume Control project with MediaPipe hand detection
- [ ] Deploy Flask apps to a cloud platform (e.g., Render or Railway)

---

## 📜 License

This project is open source and available under the [MIT License](LICENSE).

---

<div align="center">
  <sub>Built with ❤️ while learning Machine Learning from scratch.</sub>
</div>
