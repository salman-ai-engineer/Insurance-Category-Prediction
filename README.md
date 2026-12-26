# 🏥 Insurance Category Prediction

A Machine Learning-based web application that predicts an individual's insurance premium category (Low, Medium, or High) based on personal, financial, and lifestyle-related information.

This project was developed as a **hands-on learning project** to understand Machine Learning concepts and learn how to integrate a trained ML model with FastAPI, build an interactive frontend, and containerize an application using Docker.

## 🎯 Project Objectives

The primary objective of this project is to understand the complete workflow of developing a Machine Learning application and connecting it to a backend API.

Key learning objectives:

- Understand Machine Learning classification concepts.
- Implement a Random Forest Classifier using Scikit-learn.
- Learn how to save and load ML models using Pickle.
- Understand how to integrate a saved ML model with FastAPI.
- Build REST API endpoints for ML model predictions.
- Understand how user input is processed and passed to an ML model.
- Learn the difference between `predict()` and `predict_proba()`.
- Validate API input using Pydantic.
- Connect a Streamlit frontend with a FastAPI backend.
- Understand Docker fundamentals and application containerization.

## 🚀 Features

- Predicts insurance premium categories: Low, Medium, and High.
- Uses a Random Forest Classifier for classification.
- Displays prediction probabilities for each category.
- FastAPI-based REST API for model predictions.
- Interactive frontend built with Streamlit.
- Input validation using Pydantic.
- Model serialization and loading using Pickle.
- Docker support for containerization.

## 🤖 Machine Learning Model

**Algorithm:** Random Forest Classifier

Random Forest is an ensemble learning algorithm that combines multiple decision trees to make predictions.

In this project, the Random Forest Classifier is used to classify insurance premium categories based on the provided input features.

The model provides:

- Predicted insurance premium category.
- Probability scores for each predicted class.

**Educational Disclaimer:** This project is built for learning and experimentation. The model is not trained or validated on real-world production insurance data. Its predictions are intended only to demonstrate Machine Learning concepts and integration, not for actual insurance premium decisions.

## 🔄 Application Workflow

The application demonstrates how a Machine Learning model can be integrated into a complete web application.

```text
              User Input
                  |
                  v
           Streamlit Frontend
                  |
                  v
             HTTP Request
                  |
                  v
            FastAPI Backend
                  |
                  v
          Pydantic Validation
                  |
                  v
         Load Saved ML Model (.pkl)
                  |
                  v
       Random Forest Classifier
                  |
                  v
          Generate Prediction
                  |
                  v
           JSON Response
                  |
                  v
        Display Result in Streamlit
```

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data manipulation and processing |
| NumPy | Numerical computations |
| Scikit-learn | Machine Learning |
| Random Forest | Classification algorithm |
| Pickle | Model serialization |
| FastAPI | Backend API development |
| Streamlit | Frontend development |
| Pydantic | Input validation |
| Requests | HTTP communication |
| Docker | Application containerization |

## 📂 Project Structure

```text
Insurance-Category-Prediction/
│
├── config/
│
├── model/
│   ├── model.pkl
│   └── predict.py
│
├── schema/
│   ├── user_input.py
│   └── prediction_response.py
│
├── app.py
├── fronted.py
├── Dockerfile
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/salman-ai-engineer/Insurance-Category-Prediction.git
```

### 2. Navigate to the Project Directory

```bash
cd Insurance-Category-Prediction
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

## ▶️ Running the Application

The application consists of two components:

- FastAPI Backend
- Streamlit Frontend

### 1. Start the FastAPI Backend

```bash
python -m uvicorn app:app --reload
```

Backend URL:

`http://127.0.0.1:8000`

Interactive API Documentation:

`http://127.0.0.1:8000/docs`

### 2. Start the Streamlit Frontend

Open another terminal, activate the virtual environment, and run:

```bash
python -m streamlit run fronted.py
```

Streamlit will provide a local URL to access the application.

## 🔗 API Endpoint

**Prediction API**

| Method | Endpoint |
|---|---|
| POST | `/predict` |

Base URL:

`http://127.0.0.1:8000`

The API accepts user information, processes the input, passes it to the Machine Learning model, and returns the predicted insurance category along with class probabilities in JSON format.

## 🐳 Docker Support

This project includes a Dockerfile to understand application containerization.

Docker helps package an application and its dependencies into a portable container, making it easier to run across different environments.

## 📚 Key Learning Outcomes

Through this project, I gained practical exposure to:

- Machine Learning classification using Random Forest.
- Understanding the ML prediction pipeline.
- Saving and loading trained models using Pickle.
- Integrating Machine Learning models with FastAPI.
- Creating REST APIs for Machine Learning predictions.
- Understanding `predict()` and `predict_proba()`.
- Validating incoming data using Pydantic.
- Connecting frontend and backend through HTTP requests.
- Handling JSON API responses.
- Understanding Docker and containerization.

## ⚠️ Disclaimer

This is an educational project developed for learning and experimentation. The Machine Learning model has not been trained or validated using real-world production insurance data.

Predictions are not intended for actual insurance premium estimation or financial decision-making.

## 👨‍💻 Author

**Md Salman Khan**

Software Developer | Python | Machine Learning | FastAPI | Generative AI

- GitHub: [@salman-ai-engineer](https://github.com/salman-ai-engineer)

---

⭐ If you find this project interesting, consider giving it a star!
