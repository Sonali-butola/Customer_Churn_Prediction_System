# Customer Churn Prediction System
### MSc Data Science – Second Year Project

A Machine Learning-Based Customer Churn Prediction and Analytics System developed using Python, Flask, Pandas, Scikit-learn, HTML, CSS, and JavaScript.

---

## 1. Project Overview

The **Customer Churn Prediction System** is a web-based application designed to predict whether a customer is likely to leave a company's services or continue using them.

Customer churn is one of the major challenges faced by businesses, especially in the telecommunications industry. When customers discontinue their services, businesses may experience revenue loss and reduced customer retention.

This project uses Machine Learning techniques to analyze customer information, identify patterns in customer behaviour, and predict the possibility of customer churn.

The system also provides an interactive analytics dashboard containing visualizations and important business metrics to help understand customer churn patterns.

The main purpose of this project is to support businesses in identifying high-risk customers and making better customer retention decisions.

## 2. Problem Statement

Customer churn directly affects business growth, revenue, and customer relationships.

Traditional methods of identifying customers who may leave a service are often time-consuming and may not identify potential churn risks early.

Therefore, there is a need for a predictive system that can:

- Analyze historical customer data.
- Identify factors associated with customer churn.
- Predict whether a customer is likely to leave.
- Visualize customer churn patterns.
- Support customer retention strategies through data-driven insights.

This project addresses these challenges using Machine Learning and data analytics.

## 3. Project Objectives

The main objectives are:

1. To understand and analyze customer churn behaviour.
2. To collect and preprocess customer churn data.
3. To identify important features influencing customer churn.
4. To develop a Machine Learning model for churn prediction.
5. To predict whether a customer is likely to churn or stay.
6. To evaluate the performance of the trained model.
7. To develop a web application using Flask.
8. To create an interactive dashboard with data visualizations.
9. To provide useful insights that can support customer retention.

## 4. Dataset Information

This project uses the **IBM Telco Customer Churn Dataset**.

The dataset is a publicly available educational dataset used for customer churn analysis and Machine Learning experiments.

**Dataset details:**

| Description | Information |
|---|---|
| Dataset Name | IBM Telco Customer Churn |
| File Format | CSV |
| Original Records | 7,043 |
| Original Columns | 21 |
| Target Variable | Churn |
| Prediction Type | Binary Classification |
| Target Values | Yes / No |
| Data Source | IBM GitHub Repository |

**Dataset Source:**

https://github.com/IBM/telco-customer-churn-on-icp4d

**Direct CSV Download:**

https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/master/data/Telco-Customer-Churn.csv

### Important Dataset Features

- Customer ID
- Gender
- Senior Citizen
- Partner
- Dependents
- Tenure
- Phone Service
- Internet Service
- Online Security
- Online Backup
- Device Protection
- Tech Support
- Streaming TV
- Streaming Movies
- Contract
- Paperless Billing
- Payment Method
- Monthly Charges
- Total Charges
- Churn

The target column, `Churn`, indicates whether a customer has discontinued the service.

- Yes – Customer has left the service.
- No – Customer continues using the service.

The original dataset contains 7,043 records. After preprocessing, the cleaned dataset used in the dashboard contains 7,032 customer records.

## 5. Technologies Used

### Programming Language
- Python

### Machine Learning and Data Analysis
- Pandas
- NumPy
- Scikit-learn

### Data Visualization
- Matplotlib
- Seaborn

### Web Development
- HTML
- CSS
- JavaScript
- Flask

### Development Environment
- Visual Studio Code
- Jupyter Notebook
- Git
- GitHub

## 6. Project Methodology

The project follows these major steps:

**Step 1: Data Collection**

The IBM Telco Customer Churn dataset is collected in CSV format.

**Step 2: Data Preprocessing**

The dataset is cleaned and prepared for analysis.

Activities include:
- Handling missing values.
- Removing unnecessary columns.
- Converting data types.
- Encoding categorical variables.
- Preparing the dataset for Machine Learning.

**Step 3: Exploratory Data Analysis (EDA)**

Customer information is analyzed to identify patterns and relationships.

**Step 4: Feature Engineering**

Important customer features are selected and transformed for model training.

**Step 5: Model Training**

A Machine Learning classification model is trained using the prepared dataset.

**Step 6: Model Evaluation**

The trained model is evaluated to understand its prediction performance.

**Step 7: Web Application Development**

A Flask-based web application is developed to allow users to enter customer information and receive churn predictions.

**Step 8: Dashboard Development**

An analytics dashboard displays customer statistics and graphical analysis.

## 7. Application Features

The system provides the following features:

### A. Customer Information Form

Users can enter customer details such as:

- Customer Tenure (Months)
- Monthly Charges
- Total Charges
- Contract Type
- Internet Service
- Payment Method

### B. Customer Churn Prediction

After entering customer information, users can click the **Predict Churn** button.

The trained Machine Learning model analyzes the information and predicts whether the customer is likely to:

- Churn – Customer is likely to leave.
- Stay – Customer is likely to continue the service.

### C. Analytics Dashboard

The dashboard provides an overview of customer information and churn-related insights.

It displays:

- Total Customers
- Churned Customers
- Customer Churn Rate
- Model Accuracy

### D. Data Visualization

The dashboard includes four important visualizations:

1. **Customer Churn Distribution:** Displays the number of customers who stayed and customers who churned.

2. **Correlation Heatmap:** Shows relationships between selected numerical customer features.

3. **Monthly Charges Analysis:** Compares monthly charges between customers who stayed and customers who churned.

4. **Customer Tenure Analysis:** Shows the relationship between customer tenure and churn behaviour.

## 8. Project Results

The current dashboard displays the following dataset statistics:

| Performance Metric | Displayed Value |
|---|---:|
| Total Customers | 7,032 |
| Churned Customers | 1,869 |
| Customer Churn Rate | 26.58% |
| Model Accuracy | 74.41% |

*Note: The accuracy displayed in the current application should be verified against the actual evaluation output from the trained model before being treated as the final measured accuracy.*

These results help provide an overview of customer churn behaviour and the prediction system.

## 9. Project Folder Structure

```text
Customer_Churn_Prediction_System/
│
├── css/
│
├── data/
│   ├── cleaned_customer_churn.csv
│   └── Telco-Customer-Churn.csv
│
├── images/
│
├── models/
│   └── churn_model.pkl
│
├── notebooks/
│   ├── data_analysis.py
│   ├── preprocessing.py
│   ├── requirements.txt
│   └── train_models.py
│
├── static/
│   ├── churn_distribution.png
│   ├── correlation_heatmap.png
│   ├── monthly_charges.png
│   └── tenure_analysis.png
│
├── templates/
│   ├── dashboard.html
│   ├── index.html
│   └── result.html
│
├── app.py
├── check_installation.py
├── requirements.txt
└── README.md
```

## 10. Installation and Execution

Follow these steps to run the project on your local computer.

### Step 1: Clone the Repository

```bash
git clone https://github.com/Sonali-butola/Customer_Churn_Prediction_System.git
```

### Step 2: Open the Project Folder

```bash
cd Customer_Churn_Prediction_System
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### Step 5: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 6: Run the Flask Application

```bash
python app.py
```

### Step 7: Open the Application

Open your browser and visit:

```text
http://127.0.0.1:5000/
```

The Customer Churn Prediction System will now be available locally.

## 11. Expected Outcomes

The expected outcomes of this project are:

- Successful analysis of customer churn data.
- Identification of important customer churn patterns.
- Development of a trained Machine Learning prediction model.
- Prediction of customer churn using customer information.
- Visualization of customer churn statistics.
- Development of a user-friendly web application.
- Generation of useful insights to support customer retention.

## 12. Future Scope

The project can be enhanced with the following features:

1. Integration of additional Machine Learning algorithms.
2. Comparison of different model performances.
3. Implementation of Deep Learning models.
4. Customer churn risk classification (Low, Medium, High).
5. Personalized customer retention recommendations.
6. Customer prediction history and report generation.
7. Improved dashboard with additional interactive charts.
8. Deployment of the application on a cloud platform.

## 13. Conclusion

The Customer Churn Prediction System demonstrates how Machine Learning and data analytics can be used to understand customer behaviour and predict customer churn.

By combining data preprocessing, exploratory data analysis, Machine Learning, and Flask-based web development, the project provides a practical approach to customer churn prediction.

The system can help businesses identify customers who may discontinue their services and support better customer retention strategies.

This project also demonstrates the practical application of Data Science concepts in solving real-world business problems.

## 14. Author

**Project:** Customer Churn Prediction System

**Academic Program:** M.Sc. Data Science – Second Year

**Project Domain:** Machine Learning, Data Analytics and Web Application Development

**Repository:** Customer_Churn_Prediction_System

---

*Developed as part of the M.Sc. Data Science academic project.*