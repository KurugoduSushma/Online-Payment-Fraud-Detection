from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# Ensure payments.pkl is in your project folder
model = pickle.load(open("payments.pkl", "rb"))

# Mapping types to match your LabelEncoder from Colab
type_mapping = {
    'PAYMENT': 0, 'TRANSFER': 1, 'CASH_OUT': 2, 'DEBIT': 3, 'CASH_IN': 4
}

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/predict", methods=["POST"])
def predict():
    try:
        # Extracting the 7 features from your form
        features = [
            float(request.form['step']),
            float(type_mapping.get(request.form['type'].upper(), 0)),
            float(request.form['amount']),
            float(request.form['oldbalanceOrg']),
            float(request.form['newbalanceOrig']),
            float(request.form['oldbalanceDest']),
            float(request.form['newbalanceDest']),
            0.0 # 8th Feature Placeholder for your specific model requirement
        ]
        
        data = np.array(features).reshape(1, -1)
        prediction = model.predict(data)[0]
        
        # We pass simple strings to avoid HTML rendering errors
        result_text = "is Fraud" if prediction == 1 else "is not Fraud"
        
        return render_template("submit.html", result=result_text)
        
    except Exception as e:
        # If there's an error, display it in the result box
        return render_template("predict.html", prediction_text=f"Error: {str(e)}")

@app.route("/result/<res>")
def final_result(res):
    return render_template("predict.html", prediction_text=res)

if __name__ == "__main__":
    app.run(debug=True)