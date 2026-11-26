# 🚢 Titanic Survival Prediction Web App

A Machine Learning web application that predicts whether a passenger would have survived the Titanic disaster based on passenger details.

The application uses a Decision Tree Classifier and is built with Python and Streamlit.

## 📌 Project Overview

This project converts a Machine Learning model into an interactive web application. Users can enter passenger information such as passenger class, age, sex, fare, and family details to receive a survival prediction.

## ✨ Features

- Predict passenger survival using Machine Learning
- Interactive user-friendly interface
- Passenger details input form
- Decision Tree Classifier
- Data preprocessing and handling of missing values
- Model saving and loading using Joblib
- Real-time prediction through Streamlit

## 🛠️ Technologies Used

- Python
- Streamlit
- Scikit-learn
- Pandas
- Joblib

## 📊 Dataset

The project uses the Titanic passenger dataset.

Dataset source:

https://github.com/mwaskom/seaborn-data/blob/master/titanic.csv

Selected features:
- Passenger Class (`pclass`)
- Sex (`sex`)
- Age (`age`)
- Siblings/Spouses (`sibsp`)
- Parents/Children (`parch`)
- Fare (`fare`)
- Embarkation Port (`embarked`)

Target:
- `survived` – 0 means did not survive, 1 means survived

## 🤖 Machine Learning Model

A Decision Tree Classifier is used to predict passenger survival.

The model is trained using Scikit-learn and saved as a `.pkl` file using Joblib.

## 📁 Project Structure

```text
Titanic-Survival-App/
│
├── app.py
├── train_model.py
├── titanic_model.pkl
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project folder

```bash
cd Titanic-Survival-App
```

### 3. Install dependencies

```bash
py -m pip install -r requirements.txt
```

### 4. Run the application

```bash
py -m streamlit run app.py
```

The application will open in your browser.

## 🖥️ How to Use

1. Open the Titanic Survival Prediction web application.
2. Select the passenger class.
3. Enter the passenger's age and other details.
4. Click the **Predict Survival** button.
5. View the predicted survival result.

## 📷 Screenshots

Add screenshots of your application here.

Example:

```markdown
![Titanic Survival Predictor](screenshot.png)
```

## 🎯 Project Objective

The objective of this project is to understand the basic Machine Learning workflow, including data preprocessing, model training, prediction, and deployment using Streamlit.

## ⚠️ Limitations

- Predictions are based on historical Titanic passenger data.
- The model uses only selected passenger features.
- Predictions are not guaranteed to be accurate.
- The application is developed for educational and learning purposes.

## 👩‍💻 Author

**Yuthika M**

## 📄 License

This project is created for educational purposes.
