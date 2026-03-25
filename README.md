# 💳 Credit Card Fraud Detection System

## Overview
This project is an end-to-end Machine Learning system designed to identify fraudulent credit card transactions. Because fraud is highly imbalanced (making up only 0.17% of transactions), this project utilizes SMOTE(Synthetic Minority Over-sampling Technique) to balance the training data, allowing the AI to learn effectively.

## Tech Stack
* **Data Science:** Python, Pandas, Scikit-Learn
* **Imbalance Handling:** Imbalanced-Learn (SMOTE)
* **Model:** Random Forest Classifier
* **Web App:** Streamlit
* **Data Set:** https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud
## How to Run
1. Install dependencies: `pip install -r requirements.txt`
2. Run the dashboard: `streamlit run app.py`