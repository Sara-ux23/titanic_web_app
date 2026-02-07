from flask import Flask, render_template, request
import joblib
import numpy as np

app = Flask(__name__)

# Load trained model
model = joblib.load("titanic_rf_model.pkl")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    # Get values from form
    pclass = int(request.form["pclass"])
    sex = int(request.form["sex"])
    age = float(request.form["age"])
    sibsp = int(request.form["sibsp"])
    parch = int(request.form["parch"])
    fare = float(request.form["fare"])
    embarked = int(request.form["embarked"])

    # Model expects 7 features
    features = np.array([[pclass, sex, age, sibsp, parch, fare, embarked]])

    prediction = model.predict(features)[0]

    result = "Survived 🎉" if prediction == 1 else "Did Not Survive ❌"

    return render_template("index.html", prediction=result)

if __name__ == "__main__":
    app.run()