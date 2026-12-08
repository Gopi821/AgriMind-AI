# 🌱 AgriMind AI – AI-Powered Smart Agriculture Decision Copilot

## 📌 Project Overview

AgriMind AI is a machine learning-based crop recommendation system designed to help farmers identify suitable crops based on soil nutrient values and weather conditions.

The system uses a Random Forest Classification algorithm to predict the most suitable crop using soil and environmental parameters. It provides an interactive interface through Streamlit and connects to a FastAPI backend for predictions.

## 🎯 Project Objectives

- Recommend suitable crops based on soil nutrients and weather conditions.
- Analyze agricultural data using Exploratory Data Analysis (EDA).
- Build and evaluate a machine learning classification model.
- Integrate the trained model with FastAPI.
- Develop an interactive dashboard using Streamlit.

## 🚀 Key Features

- Crop recommendation using Machine Learning.
- Exploratory Data Analysis and data visualization.
- Soil nutrient analysis (N, P, K).
- Weather condition analysis.
- Random Forest classification model.
- FastAPI-based prediction API.
- Interactive Streamlit dashboard.
- Real-time predictions through the application.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Scikit-learn | Machine Learning |
| Random Forest | Crop classification |
| FastAPI | Backend API |
| Streamlit | Frontend dashboard |
| Joblib | Model saving and loading |

## 📊 Dataset Information

The project uses a crop recommendation dataset containing 2,200 records and 22 crop categories.

**Input Features:**

- Nitrogen (N)
- Phosphorus (P)
- Potassium (K)
- Temperature
- Humidity
- Soil pH
- Rainfall

**Target Variable:** Crop label

## 🤖 Machine Learning Model

Algorithm: Random Forest Classifier

- Training data: 80%
- Testing data: 20%
- Training records: 1,760
- Testing records: 440
- Test accuracy: 99.55%

The model was evaluated using accuracy, precision, recall, F1-score, and a classification report.

*Note: Accuracy represents performance on the test split of this dataset and does not guarantee equivalent performance in real agricultural conditions.*

## 📁 Project Structure

```text
AgriMind_AI/
│
├── backend/
│   ├── main.py
│   └── predict.py
│
├── datasets/
│   ├── raw/
│   └── processed/
│
├── frontend/
│   └── app.py
│
├── models/
│   └── crop_recommendation_model.pkl
│
├── notebooks/
│   ├── 01_data_analysis.py
│   └── 02_prepare_data.py
│
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project directory

```bash
cd AgriMind_AI
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

Windows:

```bash
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Start the FastAPI backend

```bash
uvicorn backend.main:app --reload
```

Backend API:

http://127.0.0.1:8000

API documentation:

http://127.0.0.1:8000/docs

### 7. Start the Streamlit frontend

Open another terminal and run:

```bash
streamlit run frontend/app.py
```

Frontend dashboard:

http://localhost:8501

## 🔍 API Endpoint

**POST /api/predict-crop**

Example input:

```json
{
  "N": 90,
  "P": 42,
  "K": 43,
  "temperature": 25.5,
  "humidity": 80,
  "ph": 6.5,
  "rainfall": 200
}
```

Example response:

```json
{
  "status": "success",
  "recommended_crop": "rice",
  "message": "AgriMind AI recommends rice"
}
```

## 📚 Learning Outcomes

Through this project, I gained practical experience in:

- Data cleaning and preprocessing.
- Exploratory Data Analysis.
- Data visualization.
- Machine Learning model development.
- Model evaluation and prediction.
- Building REST APIs using FastAPI.
- Developing interactive applications using Streamlit.
- Integrating Machine Learning models with web applications.

## 🔮 Future Enhancements

- Fertilizer recommendation system.
- Plant disease detection using Computer Vision.
- Weather API integration.
- Multilingual farmer assistance.
- AI-powered agricultural chatbot.

## 👨‍💻 Author

Developed as a hands-on Machine Learning and AI project to explore the application of Artificial Intelligence in smart agriculture.

---

⭐ If you find this project interesting, feel free to explore the repository!
