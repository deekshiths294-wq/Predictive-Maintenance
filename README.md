# ⚙️ Predictive Maintenance System

An intelligent Machine Learning-based system that predicts potential industrial machine failures using operating parameters and a Decision Tree Classifier.

## 🚀 Live Demo

[Open the Application](https://predictive-maintenance-qyfnpkok8c3kd7dbvxdfqr.streamlit.app/)

## ✨ Features

- Overview dashboard with project statistics.
- Machine failure prediction using six input parameters.
- Model performance evaluation.
- Interactive Streamlit interface.
- Yellow and white industrial dashboard theme.

## 📊 Dataset

**AI4I 2020 Predictive Maintenance Dataset**

- Total records: 10,000
- Original columns: 14
- Input features: 6
- Target: Machine Failure

### Input Parameters

1. Machine Type
2. Air Temperature (K)
3. Process Temperature (K)
4. Rotational Speed (rpm)
5. Torque (Nm)
6. Tool Wear (min)

## 🧠 Machine Learning

- Algorithm: Decision Tree Classifier
- Data balancing: SMOTE
- Training/testing split: 80:20
- Prediction: Normal (0) or Failure (1)

## 📈 Model Performance

| Metric | Result |
|---|---:|
| Accuracy | 95.9% |
| Failure Precision | 40% |
| Failure Recall | 67% |
| Failure F1-score | 50% |

The model detected 41 actual failures and missed 20 failures in the test dataset.

## 🛠️ Technologies Used

- Python
- Streamlit
- Pandas
- Scikit-learn
- Imbalanced-learn (SMOTE)
- Pickle
- Jupyter Notebook
- Git and GitHub

## 📁 Project Structure

```text
Predictive-Maintenance/
│
├── .streamlit/
│   └── config.toml
│
├── Model/
│   └── model.pkl
│
├── assets/
│   └── logo.png
│
├── pages/
│   ├── 1_Overview.py
│   ├── 2_Prediction.py
│   ├── 3_Model_Performance.py
│   └── 4_About_Project.py
│
├── deployment.py
├── requirements.txt
├── train.ipynb
├── report.html
└── README.md
```

## ⚙️ How to Run Locally

**1. Clone the repository**

```bash
git clone https://github.com/deekshiths294-wq/Predictive-Maintenance.git
```

**2. Open the project folder**

```bash
cd Predictive-Maintenance
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Run the application**

```bash
streamlit run deployment.py
```

## 🎯 Project Objective

To demonstrate how Machine Learning can help identify potential industrial machine failures and support timely maintenance decisions.

## 🔮 Future Enhancements

- Real-time sensor monitoring.
- Improved failure detection.
- Advanced machine learning algorithms.
- Maintenance alerts and notifications.

## 👨‍💻 Author

**Deekshith Shetty**

[GitHub Profile](https://github.com/deekshiths294-wq)

---

⭐ If you find this project useful, consider giving it a star!
