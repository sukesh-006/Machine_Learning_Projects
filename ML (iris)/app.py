from flask import Flask, render_template, request
import joblib
import numpy as np

app = Flask(__name__)
model = joblib.load('iris_model.pkl')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    features = [float(x) for x in request.form.values()]
    final = [np.array(features)]
    prediction = model.predict(final)
    
    species = ['Setosa', 'Versicolor', 'Virginica']
    result = species[prediction[0]]

    return render_template('result.html', prediction=result)

if __name__ == '__main__':
    app.run(debug=True)
