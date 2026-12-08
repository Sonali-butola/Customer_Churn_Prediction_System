
from flask import Flask, render_template, request
import joblib
import os
import pandas as pd

app = Flask(__name__)

# 1. Get project directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# 2. Load trained Machine Learning model
MODEL_PATH = os.path.join(
    BASE_DIR,
    "models",
    "churn_model.pkl"
)

model = joblib.load(MODEL_PATH)

print("Customer Churn Model Loaded Successfully!")


# 3. Home page
@app.route("/")
def home():
    return render_template("index.html")


# 4. Prediction route
@app.route("/predict", methods=["POST"])
def predict():

    try:

        # Get customer information from website
        customer_data = {

            "tenure": int(request.form["tenure"]),

            "MonthlyCharges": float(
                request.form["MonthlyCharges"]
            ),

            "TotalCharges": float(
                request.form["TotalCharges"]
            ),

            "Contract": request.form["Contract"],

            "InternetService": request.form["InternetService"],

            "PaymentMethod": request.form["PaymentMethod"]
        }

        # Convert input into DataFrame
        input_data = pd.DataFrame([customer_data])

        # Predict customer churn
        prediction = model.predict(input_data)[0]

        # Calculate churn probability
        if hasattr(model, "predict_proba"):
            probability = model.predict_proba(
                input_data
            )[0][1] * 100
        else:
            probability = None

        # Display prediction result
        if prediction == 1:
            result = "Likely to Churn"
        else:
            result = "Likely to Stay"

        return render_template(
            "result.html",
            prediction=result,
            probability=round(probability, 2)
            if probability is not None else None
        )

    except Exception as e:

        return f"Prediction Error: {str(e)}"

@app.route("/dashboard")
def dashboard():

    import pandas as pd

    data = pd.read_csv(
        "data/cleaned_customer_churn.csv"
    )

    total_customers = len(data)

    churned_customers = (
        data["Churn"].astype(str).str.strip().eq("Yes").sum()
    )

    churn_rate = round(
        (churned_customers / total_customers) * 100, 2
    )

    return render_template(
        "dashboard.html",
        total_customers=total_customers,
        churned_customers=churned_customers,
        churn_rate=churn_rate,
        accuracy="74.41%"
    )

# 5. Run Flask application
if __name__ == "__main__":
    app.run(debug=True)


@app.route("/dashboard")
def dashboard():

    import pandas as pd

    data = pd.read_csv(
        "data/cleaned_customer_churn.csv"
    )

    total_customers = len(data)

    churned_customers = (
        data["Churn"].astype(str).str.strip().eq("Yes").sum()
    )

    churn_rate = round(
        (churned_customers / total_customers) * 100, 2
    )

    return render_template(
        "dashboard.html",
        total_customers=total_customers,
        churned_customers=churned_customers,
        churn_rate=churn_rate,
        accuracy="74.41%"
    )