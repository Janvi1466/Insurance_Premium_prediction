# 🏥 Insurance Premium Prediction

An end-to-end Machine Learning project that predicts insurance premiums based on user-specific information. The trained ML model is deployed as a REST API using **FastAPI** and containerized using **Docker** for easy deployment and portability.

## 🚀 Project Overview

The Insurance Premium Prediction system takes relevant user information as input and uses a trained Machine Learning model to estimate the insurance premium.

The application provides a REST API through FastAPI, allowing users or other applications to send input data and receive predictions in JSON format.

## ✨ Features

- **Machine Learning Model:** Predicts insurance premiums using user-specific attributes.
- **FastAPI Integration:** Provides REST API endpoints for model predictions.
- **Input Validation:** Uses Pydantic schemas to validate incoming data.
- **Health Check Endpoint:** Checks application status and model availability.
- **Dockerized Application:** Packages the application and its dependencies into a Docker container.
- **Modular Code Structure:** Separates API logic, model prediction logic, configuration and input/output schemas.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Scikit-learn | Machine Learning |
| Pandas & NumPy | Data processing |
| FastAPI | Backend API development |
| Pydantic | Data validation |
| Uvicorn | ASGI server |
| Docker | Application containerization |

## 📂 Project Structure

```text
Insurance_Premium_prediction/
│
├── config/
│   └── Configuration files
│
├── model/
│   └── Model and prediction logic
│
├── schema/
│   └── Input and output schemas
│
├── app.py
├── Dockerfile
├── requirements.txt
└── README.md
```

## 📥 Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Janvi1466/Insurance_Premium_prediction.git
```

### 2. Navigate to the project directory

```bash
cd Insurance_Premium_prediction
```

### 3. Create a virtual environment

```bash
python -m venv myenv
```

Activate it on Windows:

```bash
myenv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the FastAPI application

```bash
uvicorn app:app --reload
```

The application will be available at:

`http://127.0.0.1:8000`

## 🔗 API Endpoints

| Endpoint | Method | Description |
|---|---|---|
| `/` | GET | Returns the application welcome message |
| `/health` | GET | Checks application and ML model status |
| `/predict` | POST | Accepts user data and returns the predicted insurance premium |

### Interactive API Documentation

FastAPI automatically generates interactive API documentation.

Once the application is running, visit:

`http://127.0.0.1:8000/docs`

Use the Swagger UI to explore endpoints, provide input data and test predictions.

## 🐳 Docker Setup

This project is containerized using Docker to ensure consistent execution across different environments.

### 1. Build the Docker image

Run the following command from the project root directory:

```bash
docker build -t insurance-premium-api .
```

### 2. Run the Docker container

```bash
docker run -d -p 8000:8000 --name insurance-api insurance-premium-api
```

### 3. Access the application

Open your browser and visit:

`http://localhost:8000`

For interactive API testing:

`http://localhost:8000/docs`

### 4. Stop the container

```bash
docker stop insurance-api
```

## ⚙️ Input Features

The prediction API accepts the following user attributes:

- **BMI:** Body Mass Index.
- **Age Group:** User's age category.
- **Lifestyle Risk:** Lifestyle-related risk category.
- **City Tier:** Classification of the user's city.
- **Income (LPA):** Annual income in lakhs per annum.
- **Occupation:** User's occupation category.

These attributes are passed to the trained Machine Learning model to generate an insurance premium prediction.

## 📌 Future Enhancements

- Develop a user-friendly frontend for interacting with the prediction API.
- Deploy the containerized application on a cloud platform.
- Improve model performance through experimentation and hyperparameter tuning.
- Add prediction monitoring and logging.

## 👩‍💻 Author

**Janvi Minda**

B.Tech – Artificial Intelligence & Data Science

GitHub: [Janvi1466](https://github.com/Janvi1466)

---
