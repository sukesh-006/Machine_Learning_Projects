# Iris Flower Classifier — Flask App

A Decision Tree classification model served via a Flask web application. Enter sepal and petal measurements and get back the predicted Iris species (Setosa, Versicolor, or Virginica).

---

## 📊 Dataset

- **Files:** `iris.data` / `bezdekIris.data` (identical content, ~4.5 KB each)
- **Source:** [UCI Machine Learning Repository — Iris Dataset](https://archive.ics.uci.edu/ml/datasets/iris)
- **Features:** Sepal Length, Sepal Width, Petal Length, Petal Width (cm)
- **Target:** Species — Setosa (0), Versicolor (1), Virginica (2)
- **Rows:** 150

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3.x | Language |
| Flask | Web framework |
| scikit-learn | Decision Tree Classifier |
| pandas / NumPy | Data handling |
| joblib | Model serialization |

---

## 🧠 Approach

1. Load Iris dataset via `sklearn.datasets.load_iris()`
2. Train a `DecisionTreeClassifier` on the full dataset
3. Serialize model to `iris_model.pkl` with `joblib`
4. Flask app loads the `.pkl` and serves predictions via a form

---

## ▶️ How to Run

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. (Optional) Retrain the model — only needed if iris_model.pkl is missing
python train_model.py

# 3. Start the Flask app
python app.py
```

Then open **http://localhost:5000** in your browser. Fill in the four measurements and click **Predict**.

---

## 🗂️ File Structure & Reference Check

```
iris-classifier-flask-app/
├── app.py              ← loads iris_model.pkl (same dir) ✅
├── train_model.py      ← saves iris_model.pkl (same dir) ✅
├── iris_model.pkl      ← pre-trained model
├── iris.data           ← raw UCI dataset
├── bezdekIris.data     ← UCI corrected version
├── iris.names          ← dataset description
├── import.py           ← standalone import helper
├── templates/
│   ├── base.html       ← base layout ✅
│   ├── index.html      ← input form (renders via Flask) ✅
│   └── result.html     ← prediction result page ✅
├── README.md
└── requirements.txt
```

> **Template check:** `app.py` calls `render_template('index.html')` and `render_template('result.html')` — both files exist in `templates/`. ✅  
> **Model check:** `app.py` calls `joblib.load('iris_model.pkl')` — file exists in same directory as `app.py`. ✅

---

## 🖼️ Screenshots

_Add screenshots of the input form and result page here after running the app._

---

## 📈 Results

Decision Tree classifier trained on the full 150-sample Iris dataset — typically achieves **~100% training accuracy** on this classic dataset. For a more robust evaluation, consider k-fold cross-validation.
