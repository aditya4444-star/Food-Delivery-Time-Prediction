# 🍔 DeliverEase – Food Delivery Time Prediction

### Machine Learning | Random Forest Regression | Streamlit

DeliverEase is a machine learning-based application that predicts food delivery time using delivery-person information, weather conditions, traffic density, vehicle details and geographical distance.

The project combines Exploratory Data Analysis (EDA), feature engineering, model training and an interactive Streamlit application.

---

## 🎯 Problem Statement

Accurately estimating food delivery time is important for improving customer satisfaction and delivery operations.

This project aims to predict the expected delivery duration based on multiple factors affecting food delivery performance.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Random Forest Regressor
- Streamlit
- Joblib

## 📂 Project Structure

```text
Food_Delivery_Time_Prediction/
│
├── Datasets/
│   └── zomato_cleaned.csv
│
├── Models/
│   └── food_delivery_prediction.pkl
│
├── Notebooks/
│   └── 01_EDA.ipynb
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 📊 Exploratory Data Analysis – Business Insights

The following insights were identified during EDA:

### 1. Delivery Distance
- Distance has a positive correlation with delivery time (approximately 0.32).
- Longer distances generally result in longer delivery durations.
- Distance alone cannot explain all variations in delivery time.

**Business implication:** Delivery platforms should consider distance alongside traffic and environmental conditions when estimating arrival times.

### 2. Road Traffic Density
- Traffic jams showed the highest median delivery time.
- Low traffic conditions showed comparatively shorter delivery times.

**Business implication:** Incorporating real-time traffic information can improve delivery-time estimates.

### 3. Weather Conditions
- Cloudy and foggy conditions showed higher average delivery times.
- Sunny conditions showed comparatively lower average delivery times.

**Business implication:** Weather information can help platforms adjust delivery estimates during unfavourable conditions.

### 4. Multiple Deliveries
- Delivery time increased considerably as the number of simultaneous deliveries increased.

**Business implication:** Better order batching and delivery allocation can reduce customer waiting time.

### 5. Delivery Person Ratings
- Delivery ratings showed a negative correlation with delivery time (approximately -0.36).

**Business implication:** Delivery performance monitoring and targeted training may help improve operational efficiency.

### 6. Vehicle Condition
- Vehicle condition showed a negative correlation with delivery time (approximately -0.24).

**Business implication:** Regular vehicle maintenance may support more efficient deliveries.

### 7. City Categories
- Semi-urban areas showed considerably higher average delivery times than urban and metropolitan areas.

**Business implication:** Delivery platforms may need different operational strategies for different city categories.

### 8. Order Type and Vehicle Type
- Order categories showed relatively similar delivery-time distributions.
- Vehicle categories also showed overlapping delivery-time distributions.

**Business implication:** These features may provide less predictive information individually than factors such as distance and traffic.

*Note: These findings describe associations in the dataset and do not establish causation.*

---

## 🤖 Machine Learning Model

**Algorithm:** Random Forest Regressor

The model was trained to estimate delivery time using relevant delivery, environmental and order-related features.

### Model Performance

| Metric | Result |
|---|---:|
| R² Score | 0.825 |
| MAE | 3.08 minutes |
| RMSE | 3.86 minutes |

The model achieved an R² score of 0.825 on the evaluated test dataset.

---

## 🚀 Application Features

- Interactive delivery-time prediction.
- Delivery-person information.
- Weather and traffic conditions.
- Vehicle and order details.
- Location-based information.
- Machine learning-powered predictions.

## 💻 Run the Project Locally

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project folder

```bash
cd Food_Delivery_Time_Prediction
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit application

```bash
streamlit run app.py
```

## 👨‍💻 Author

Developed as a Machine Learning portfolio project.

## ⭐ Project Objective

To demonstrate the practical application of machine learning in solving a real-world food delivery estimation problem.