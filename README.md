# Gender Detection - ML - scikit-learn - XGBoost

This repository contains a reproducible machine learning project for **gender detection** built around a Jupyter Notebook and CSV datasets (`train_data.csv`, `test_data.csv`).  
**Task:** Binary Classification (Gender Detection).

## 🔍 What this project covers
- Clean, reproducible ML notebook for gender detection
- End-to-end tabular ML pipeline (EDA → preprocessing → modeling → evaluation)
- Baselines with scikit-learn (e.g., Logistic Regression / RandomForest)
- Gradient boosting experiments (XGBoost)

## 🗂️ Repository structure
```
.
├── data
│   ├── raw
│   │   ├── train_data.csv
│   │   └── test_data.csv
│   └── processed/
├── notebooks
│   └── gender_detection.ipynb
├── reports
│   └── figures/
├── src
│   └── quick_check.py
├── requirements.txt
└── .gitignore
```

## 📄 Datasets
- Train rows: **8000**
- Test rows: **2000**
- Label column: **gender**
- #Numeric features: **6**, #Categorical features: **3**

**Train columns:**
- `gender`
- `age`
- `fullname`
- `username`
- `biography`
- `follower_count`
- `following_count`
- `is_business`
- `is_verified`
- `is_private`

**Test columns:**
- `age`
- `fullname`
- `username`
- `biography`
- `follower_count`
- `following_count`
- `is_business`
- `is_verified`
- `is_private`

> Note: Avoid committing sensitive data in production. These CSVs are assumed to be public-safe samples.

## ▶️ Getting started
```bash
python -m venv .venv
# activate env ...
pip install -r requirements.txt
jupyter notebook notebooks/gender_detection.ipynb
```

Optional sanity check:
```bash
python -m src.quick_check
```
