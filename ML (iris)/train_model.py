import pandas as pd
from sklearn.datasets import load_iris
from sklearn.tree import DecisionTreeClassifier
import joblib

# Load dataset
iris = load_iris()
X = pd.DataFrame(iris.data, columns=iris.feature_names)
y = iris.target

# Train the model
model = DecisionTreeClassifier()
model.fit(X, y)

# Save it to iris_model.pkl
joblib.dump(model, 'iris_model.pkl')

print("✅ Model trained and saved successfully.")
