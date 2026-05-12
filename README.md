# 📞 Telecom Customer Churn Prediction

## 🚀 Project Overview

This project focuses on predicting customer churn in the telecom industry using Machine Learning techniques. The goal is to identify customers who are likely to leave the telecom service, helping businesses improve customer retention strategies and reduce revenue loss.

The project includes:
- Data Cleaning & Preprocessing
- Exploratory Data Analysis (EDA)
- Feature Engineering
- Imbalanced Dataset Handling using SMOTE
- Machine Learning Model Building
- Hyperparameter Tuning with GridSearchCV
- Pipeline Implementation
- Model Evaluation
- Deployment using Streamlit

---

# 📂 Dataset Information

The dataset contains telecom customer information including:
- Customer Account Details
- Service Usage
- Billing Information
- Customer Support Interactions
- Churn Status

Target Variable:
- `Churn`
  - 1 → Customer Churned
  - 0 → Customer Stayed

---

# 🛠️ Technologies Used

## Programming Language
- Python

## Libraries & Frameworks
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- XGBoost
- Imbalanced-learn (SMOTE)
- Joblib
- Streamlit

---

# 📊 Exploratory Data Analysis (EDA)

Performed detailed EDA to understand:
- Customer churn patterns
- Feature relationships
- Correlation analysis
- Outlier detection
- Data distribution
- Customer behavior insights

Visualizations Used:
- Heatmaps
- Countplots
- Boxplots
- Histograms
- Feature Importance Charts
- ROC Curve
- Precision-Recall Curve

---

# ⚙️ Machine Learning Workflow

## Data Preprocessing
- Missing Value Handling
- Duplicate Removal
- Feature Scaling using StandardScaler
- Imbalanced Data Handling using SMOTE

## Models Used
- Logistic Regression
- Random Forest Classifier
- XGBoost Classifier

## Hyperparameter Tuning
Used GridSearchCV for:
- Model optimization
- Cross-validation
- Best parameter selection

## Pipeline
Implemented professional ML pipeline containing:
- StandardScaler
- SMOTE
- Machine Learning Models
- GridSearchCV

---

# 📈 Model Evaluation Metrics

Models were evaluated using:
- Accuracy Score
- Precision
- Recall
- F1-Score
- ROC-AUC Score
- Confusion Matrix

---

# 💡 Key Business Insights

- Customers with month-to-month contracts are more likely to churn.
- Higher monthly charges increase churn probability.
- Customers with shorter tenure show higher churn rates.
- Frequent customer service calls are strongly related to churn.
- Long-term customers are more loyal and less likely to leave.

---

# 🌐 Deployment

The trained model was deployed using Streamlit for real-time customer churn prediction.

Features:
- User-friendly interface
- Real-time predictions
- Automated preprocessing pipeline
- Probability prediction

---

# 📁 Project Structure

```text
Telecom_Churn_Project/
│
├── app.py
├── Best_model.pkl
├── Column_order.pkl
├── requirements.txt
├── README.md
├── Telecom_churn_prediction.ipynb
├── telecom_churn.csv
└── images/
```

---

# ▶️ How to Run the Project

## 1️⃣ Clone Repository

```bash
git clone https://github.com/Vishnutpillai
```

## 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

## 3️⃣ Run Streamlit App

```bash
streamlit run app.py
```

---

# 📌 Future Improvements

- Add SHAP Explainability
- Deploy using Docker
- Add Power BI Dashboard
- Add Deep Learning Models
- Add Real-Time API Integration

---
 ## 🌐 Live Demo
[Click Here to Use App](https://telecom-churn-prediction-2026.streamlit.app/)

---

# 👨‍💻 Author

## Vishnu T Pillai

📌 LinkedIn:
https://www.linkedin.com/in/vishnu-t-pillai

📌 GitHub:
https://github.com/Vishnutpillai

---

# ⭐ If you like this project

Give this repository a star on GitHub and support the project.

