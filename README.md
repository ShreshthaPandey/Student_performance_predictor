# 🎓 Student Performance Predictor

A Machine Learning web application built using **Streamlit** that predicts a student's exam score based on various academic and lifestyle factors. The model is trained using **Multiple Linear Regression** from Scikit-learn.

---

## 🚀 Features

* Predicts a student's exam score instantly.
* Simple and interactive Streamlit interface.
* Uses a trained Multiple Linear Regression model.
* Accepts the following inputs:

  * 📚 Study Hours Per Day
  * 🏫 Attendance Percentage
  * 😊 Mental Health Rating
  * 😴 Sleep Hours
  * 💼 Part-Time Job Status

---

## 🛠️ Technologies Used

* Python
* Streamlit
* Pandas
* NumPy
* Scikit-learn
* Joblib

---

## 📂 Project Structure

```text
student-performance-predictor/
│
├── notebook.py                # Streamlit application
├── student_model.pkl          # Trained Linear Regression model
├── model_columns.pkl          # Feature column names
└── dataset.csv                # Dataset used for training (optional)
```

---

## ⚙️ Installation

1. Clone the repository.

```bash
git clone <repository-url>
```

2. Navigate to the project directory.

```bash
cd student-performance-predictor
```

3. Create and activate a virtual environment (optional but recommended).

### Windows

```bash
python -m venv .venv
.venv\Scripts\activate
```

### macOS/Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

4. Install the required dependencies.

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

Start the Streamlit app using:

```bash
streamlit run notebook.py
```

The application will open automatically in your default web browser.

---

## 📊 Model Information

**Algorithm Used:**

* Multiple Linear Regression

**Input Features**

* Study Hours Per Day
* Attendance Percentage
* Mental Health Rating
* Sleep Hours
* Part-Time Job

**Output**

* Predicted Student Exam Score

---

## 📸 Application Preview

The application allows users to enter student information and predicts the expected exam score using the trained regression model.

---

## 📦 Requirements

```
streamlit
numpy
pandas
scikit-learn
joblib
```

---

## 👨‍💻 Author

Developed by **Shreshtha Pandey**.

---

| Metric |      Value | Interpretation                                                                             |
| ------ | ---------: | ------------------------------------------------------------------------------------------ |
| R²     | **0.8095** | The model explains about **81%** of the variation in exam scores.                          |
| MAE    |   **5.72** | Predictions are off by about **5.7 marks on average**.                                     |
| RMSE   |   **7.19** | Typical prediction error is about **7.2 marks**, with larger errors weighted more heavily. |

## 📄 License

This project is intended for educational and learning purposes.
