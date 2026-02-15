🚨 Fraud Detection System (Machine Learning)

A machine learning–based fraud detection system that analyzes financial transaction datasets and identifies fraudulent transactions using supervised learning models. The system allows users to upload transaction data, generates fraud predictions, and visualizes results through an interactive Streamlit web application.

📌 Features

Upload CSV transaction dataset

Data preprocessing and scaling

Fraud prediction using trained ML models

Visualization of fraud vs non-fraud transactions

Download predictions as CSV

Simple and interactive UI using Streamlit

🧠 Machine Learning Models Used

Random Forest Classifier

XGBoost Classifier

🛠 Tech Stack

Python

Pandas

NumPy

Scikit-learn

XGBoost

Streamlit

Matplotlib

Joblib

📂 Project Structure
Fraud Detection/
│
├── app.py
├── models/
│   ├── fraud_model.pkl
│   ├── fraud_model_xgb.pkl
│   └── scaler.pkl
│
├── notebooks/
│   └── training.ipynb
│
├── data/        (ignored in GitHub)
├── .gitignore
└── README.md

▶ How to Run the Application
1. Clone Repository
git clone https://github.com/your-username/fraud-detection-ml.git
cd fraud-detection-ml

2. Install Dependencies
pip install pandas numpy scikit-learn xgboost streamlit matplotlib joblib

3. Run Streamlit App
streamlit run app.py

📊 Input Dataset

Dataset should be in CSV format

Place dataset inside the data/ folder

Dataset is not included in this repository due to size

📈 Output

Fraud prediction for each transaction

Visualization charts

Downloadable CSV with predictions

🚀 Future Improvements

Add deep learning model

Real-time prediction API

Model performance dashboard

Authentication system

👤 Author

Manga Moukthik Anand