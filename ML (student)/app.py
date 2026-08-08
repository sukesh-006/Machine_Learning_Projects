from flask import Flask, render_template, request
import joblib
import numpy as np

app = Flask(__name__)
model = joblib.load('score_model.pkl')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    hours = float(request.form['hours'])
    pred = model.predict([[hours]])
    score = round(pred[0], 2)
    return render_template('result.html', prediction=score)

if __name__ == "__main__":
    app.run(debug=True)
