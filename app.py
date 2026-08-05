from flask import Flask, render_template, request
import pickle
import os

app = Flask(__name__)

# load trained model
model = pickle.load(open("car_model.pkl", "rb"))

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    Year = float(request.form["year"])
    Km_Driven = float(request.form["km"])
    Fuel_Type = float(request.form["fuel"])
    Seller_Type = float(request.form["seller"])
    Transmission = float(request.form["transmission"])

    prediction = model.predict([[Year, Km_Driven, Fuel_Type, Seller_Type, Transmission]])

    return render_template(
        "index.html",
        result=f"Predicted Car Price: ₹{int(prediction[0])}"
    )

if __name__ == "__main__":
    app.run(debug=True)
