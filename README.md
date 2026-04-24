# 🚨 Credit Card Fraud Detection ML API

![Python](https://img.shields.io/badge/Python-3.10-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-API-green)
![XGBoost](https://img.shields.io/badge/Model-XGBoost-orange)
![Status](https://img.shields.io/badge/Status-Production--Ready-success)

---

## 📌 Project Overview

This project builds a **complete end-to-end Machine Learning system** to detect fraudulent credit card transactions.

It includes:

* Data analysis & preprocessing
* Handling imbalanced data using SMOTE
* Advanced ML model (XGBoost)
* Model deployment using FastAPI
* Real-time prediction API

---

## 🚨 Problem Statement

Credit card fraud is rare but highly impactful.

👉 Challenges:

* Extremely imbalanced dataset (~0.02% fraud)
* Need high precision (avoid false alarms)
* Need high recall (catch fraud cases)

---

## 📂 Dataset

Dataset is not included in this repository due to size limitations.

👉 Download from Kaggle:
https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud

---

## ⚙️ Tech Stack

* Python
* Scikit-learn
* XGBoost
* Imbalanced-learn (SMOTE)
* FastAPI
* Uvicorn

---

## 🧠 ML Pipeline

```text
Raw Data → Preprocessing → SMOTE → Model Training → Evaluation → API Deployment
```

---

## 📊 Model Performance

| Metric    | Score  |
| --------- | ------ |
| Accuracy  | ~99.9% |
| Precision | High   |
| Recall    | Good   |
| F1 Score  | Strong |

> ⚠️ Accuracy alone is misleading in imbalanced datasets.

---

## 📁 Project Structure

```text
fraud-detection-ml-api/
│
├── src/
│   ├── app.py          # FastAPI server
│   ├── predict.py      # Prediction logic
│   ├── schema.py       # Input validation
│
├── notebook/
│   └── eda.ipynb
│
├── models/
│   └── fraud_model.pkl   # (Generated after training)
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 📦 Model

Model file is not included in the repository.

👉 To generate the model:

1. Run the notebook (`eda.ipynb`)
2. Train the model
3. Save it as:

```text
models/fraud_model.pkl
```

---

## 🚀 Run Locally

```bash
pip install -r requirements.txt
python -m uvicorn src.app:app --reload
```

👉 Open in browser:

```
http://127.0.0.1:8000/docs
```

---

## 🔥 API Usage

### Endpoint:

```text
POST /predict
```

### Input:

```json
{
  "features": [30 float values]
}
```

### Output:

```json
{
  "fraud": 0,
  "confidence": 0.02
}
```

---

## 📌 Key Features

✔ Handles imbalanced data using SMOTE
✔ Advanced model (XGBoost)
✔ Production-ready API
✔ Input validation with Pydantic
✔ Real-time fraud prediction

---

## 📈 Future Improvements

* Docker deployment
* Cloud hosting (AWS / Render)
* Model monitoring
* Feature importance dashboard

---

## 👨‍💻 Author

**Arijit Sen**

🔗 LinkedIn:
https://www.linkedin.com/in/arijit-sen-188864228

---

## ⭐ Support

If you like this project, consider giving it a ⭐ on GitHub!
