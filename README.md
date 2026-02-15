# 💳 Credit Card Fraud Detection System

A machine learning–based system that detects fraudulent credit card transactions using supervised learning models. The project includes model training, saving trained models, and a Streamlit web application for making predictions on uploaded transaction datasets.

---

## 🚀 Features

* Upload CSV transaction dataset
* Data preprocessing and scaling
* Fraud prediction using trained ML models
* Visualization of fraud vs non-fraud transactions
* Download predictions as CSV

---

## 🧠 Models Used

* Random Forest Classifier
* XGBoost Classifier

---

## 🛠 Tech Stack

Python, Pandas, NumPy, Scikit-learn, XGBoost, Streamlit, Matplotlib, Joblib

---

## 📁 Project Structure

```
credit-card-fraud-detection/
│
├── app.py
├── models/
│   ├── fraud_model.pkl
│   ├── fraud_model_xgb.pkl
│   └── scaler.pkl
│
├── notebooks/
│   └── fraud_detect_.ipynb
│
├── data/        (ignored in GitHub)
├── requirements.txt
├── .gitignore
└── README.md
```

---

## ▶ How to Run the Project

### 1. Clone the Repository

```bash
git clone https://github.com/Moukthik-anand/credit-card-fraud-detection.git
cd credit-card-fraud-detection
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run Streamlit App

```bash
streamlit run app.py
```

---

## 📊 Dataset

* Dataset should be in CSV format
* Place dataset inside the `data/` folder
* Dataset is not included in this repository due to size

---

## 📈 Output

* Fraud prediction for each transaction
* Charts showing fraud distribution
* Downloadable CSV with predictions

---

## 🔮 Future Improvements

* Add deep learning model
* Deploy to Streamlit Cloud
* Add real-time prediction API

---

## 👤 Author

M.Moukthik Anand