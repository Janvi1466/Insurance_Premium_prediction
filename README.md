# 🏥 Insurance Premium Prediction System

An end-to-end Machine Learning application that predicts insurance premium categories based on user-specific attributes. The project integrates a trained ML model with a **FastAPI backend**, a **Streamlit frontend**, and **Docker containerization**, with deployment on **Amazon Web Services (AWS)**.

## 🚀 Project Overview

The Insurance Premium Prediction System uses Machine Learning to estimate an individual's insurance premium category based on factors such as age, BMI, lifestyle choices, annual income, city and occupation.

The application provides an interactive web interface built with Streamlit, which communicates with a FastAPI backend to process user inputs and generate predictions using the trained ML model.

The backend is containerized using Docker and deployed on AWS, making the application accessible beyond the local development environment.

## ✨ Key Features

- **Machine Learning Prediction:** Predicts insurance premium categories using a trained ML model.
- **Interactive Frontend:** User-friendly Streamlit interface for entering personal and lifestyle information.
- **REST API Integration:** FastAPI handles prediction requests and communicates with the ML model.
- **Input Validation:** Pydantic schemas ensure structured and validated API inputs.
- **Prediction Confidence:** Displays prediction confidence and class probabilities.
- **Docker Containerization:** Packages the backend application and its dependencies into a Docker image.
- **AWS Deployment:** Deploys the application infrastructure on AWS for remote accessibility.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Scikit-learn | Machine Learning model |
| Pandas & NumPy | Data processing |
| FastAPI | Backend REST API |
| Streamlit | Frontend development |
| Pydantic | Input validation |
| Uvicorn | ASGI server |
| Docker | Containerization |
| AWS | Cloud deployment |
| Requests | Frontend-backend communication |

## 🏗️ System Architecture

The application follows a frontend-backend architecture:

1. **User Input:** Users enter their details through the Streamlit interface.
2. **API Request:** The frontend sends the input data to the FastAPI backend using HTTP POST requests.
3. **Data Validation:** FastAPI validates the incoming data using Pydantic schemas.
4. **ML Prediction:** The backend processes the validated inputs and passes them to the trained Machine Learning model.
5. **Prediction Response:** The API returns the predicted insurance premium category, confidence score and class probabilities.
6. **Result Display:** Streamlit displays the prediction results to the user.

## 📂 Project Structure

```text
Insurance_Premium_prediction/
│
├── config/
│   └── Configuration files
│
├── model/
│   └── Trained ML model and prediction logic
│
├── schema/
│   └── Input and output validation schemas
│
├── app.py
│   └── FastAPI backend
│
├── frontend.py
│   └── Streamlit frontend
│
├── Dockerfile
│   └── Docker configuration
│
├── requirements.txt
│   └── Project dependencies
│
└── README.md
```

## ⚙️ Input Features

The application accepts the following user attributes:

- **Age:** User's age.
- **Weight:** Body weight in kilograms.
- **Height:** Height in metres.
- **Annual Income:** Income in lakhs per annum.
- **Smoking Status:** Indicates whether the user is a smoker.
- **City:** User's residential city.
- **Occupation:** User's occupation category.

## 📥 Installation and Local Setup

### 1. Clone the repository

```bash
git clone https://github.com/Janvi1466/Insurance_Premium_prediction.git
```

### 2. Navigate to the project directory

```bash
cd Insurance_Premium_prediction
```

### 3. Create and activate a virtual environment

```bash
python -m venv myenv
```

For Windows:

```bash
myenv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Start the FastAPI backend

```bash
uvicorn app:app --reload
```

Backend runs at:

`http://127.0.0.1:8000`

Interactive API documentation:

`http://127.0.0.1:8000/docs`

### 6. Start the Streamlit frontend

Open another terminal, activate the virtual environment and run:

```bash
streamlit run frontend.py
```

The Streamlit application will open in your browser.

**Note:** Ensure that the API_URL in `frontend.py` points to the correct running FastAPI backend. For local execution, use `http://127.0.0.1:8000/predict`.

## 🔗 API Endpoints

| Endpoint | Method | Description |
|---|---|---|
| `/` | GET | Application welcome message |
| `/health` | GET | Checks API and model health |
| `/predict` | POST | Generates an insurance premium category prediction |

## 🐳 Docker Setup

The FastAPI backend is containerized using Docker.

### Build Docker Image

```bash
docker build -t insurance-premium-api .
```

### Run Docker Container

```bash
docker run -d -p 8000:8000 --name insurance-api insurance-premium-api
```

Access the backend:

`http://localhost:8000`

API documentation:

`http://localhost:8000/docs`

### Stop the Container

```bash
docker stop insurance-api
```

## ☁️ AWS Deployment

The application has been deployed on Amazon Web Services (AWS), making the prediction system accessible remotely.

The deployed architecture connects the Streamlit frontend with the FastAPI backend, allowing users to submit information and receive predictions through the application interface.

**Live Application:** [Add your deployed frontend URL here]

## 📌 Future Enhancements

- Improve prediction performance through further model experimentation.
- Implement user authentication and prediction history.
- Add monitoring and logging for production usage.
- Enhance the frontend with additional visualizations and insights.
