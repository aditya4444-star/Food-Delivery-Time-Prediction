import streamlit as st
import pandas as pd
import joblib

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="DeliverEase | AI Delivery Predictor",
    page_icon="🍔",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# LOAD MODEL
# ==========================================

@st.cache_resource
def load_model():
    return joblib.load("Models/food_delivery_prediction.pkl")


model = load_model()


# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

/* Global background */

.stApp {
    background: #080e1c;
    color: #e5e7eb;
}

.block-container {
    max-width: 1450px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* Sidebar */

[data-testid="stSidebar"] {
    background: #101a2d;
    border-right: 1px solid #26334c;
}

[data-testid="stSidebar"] * {
    color: #dbeafe;
}

/* Hero section */

.hero {
    background: linear-gradient(120deg, #172554, #312e81, #164e63);
    border: 1px solid #3b82f6;
    border-radius: 22px;
    padding: 38px;
    margin-bottom: 28px;
    box-shadow: 0 12px 35px rgba(37,99,235,0.12);
}

.hero-tag {
    color: #67e8f9;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 2px;
}

.hero h1 {
    color: white;
    font-size: 42px;
    font-weight: 850;
    margin: 12px 0;
}

.hero p {
    color: #cbd5e1;
    font-size: 16px;
    margin-bottom: 0;
}

/* Metric cards */

.metric-card {
    background: #121e33;
    border: 1px solid #293a56;
    border-radius: 16px;
    padding: 22px;
    min-height: 125px;
}

.metric-label {
    color: #94a3b8;
    font-size: 13px;
    font-weight: 600;
}

.metric-value {
    color: #f8fafc;
    font-size: 27px;
    font-weight: 800;
    margin-top: 12px;
}

.metric-note {
    color: #38bdf8;
    font-size: 12px;
    margin-top: 5px;
}

/* Section headings */

.section-heading {
    color: #f1f5f9;
    font-size: 21px;
    font-weight: 800;
    margin-bottom: 5px;
}

.section-subtitle {
    color: #94a3b8;
    font-size: 13px;
    margin-bottom: 20px;
}

/* Input cards */

[data-testid="stVerticalBlockBorderWrapper"] {
    background: #101a2d;
    border: 1px solid #293a56;
    border-radius: 17px;
    padding: 18px;
}

/* Labels */

label {
    color: #cbd5e1 !important;
    font-weight: 600 !important;
    font-size: 13px !important;
}

/* Inputs */

div[data-baseweb="input"] > div,
div[data-baseweb="select"] > div {
    background: #1b2940 !important;
    border: 1px solid #344563 !important;
    border-radius: 9px !important;
}

input {
    color: white !important;
}

div[data-baseweb="select"] * {
    color: white !important;
}

/* Buttons */

.stButton > button,
.stFormSubmitButton > button {
    width: 100%;
    height: 54px;
    border: none;
    border-radius: 12px;
    background: linear-gradient(90deg, #2563eb, #7c3aed);
    color: white;
    font-size: 16px;
    font-weight: 800;
    transition: 0.2s;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    border: none;
    color: white;
    filter: brightness(1.15);
}

/* Prediction result */

.result-card {
    background: linear-gradient(120deg, #064e3b, #065f46);
    border: 1px solid #10b981;
    border-radius: 22px;
    padding: 35px;
    text-align: center;
    margin-top: 25px;
}

.result-label {
    color: #a7f3d0;
    font-size: 15px;
    font-weight: 700;
}

.result-value {
    color: white;
    font-size: 55px;
    font-weight: 900;
    margin: 12px 0;
}

.result-caption {
    color: #d1fae5;
    font-size: 14px;
}

/* Footer */

.footer {
    text-align: center;
    color: #64748b;
    font-size: 12px;
    padding: 35px 0 10px;
}

hr {
    border-color: #26334c !important;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown("""
    <div style="padding:15px 5px 25px;">
        <h1 style="color:#67e8f9;font-size:27px;">
            🍔 DeliverEase
        </h1>
        <p style="color:#94a3b8;font-size:12px;">
            INTELLIGENT DELIVERY PLATFORM
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("### Navigation")

    st.markdown("""
    <div style="
        background:#1d3151;
        padding:13px;
        border-radius:10px;
        color:white;
        margin-bottom:8px;">
        🏠 &nbsp; Delivery Predictor
    </div>
    <div style="padding:13px;color:#94a3b8;">
        📊 &nbsp; Model Performance
    </div>
    <div style="padding:13px;color:#94a3b8;">
        ℹ️ &nbsp; About Project
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("### Model Information")

    st.markdown("""
    **Algorithm**

    Random Forest Regressor

    **Optimization**

    RandomizedSearchCV

    **Evaluation**

    Test Dataset
    """)

    st.divider()

    st.caption("Built with Python • Scikit-learn • Streamlit")


# ==========================================
# HERO SECTION
# ==========================================

st.html("""
<div style="
    background: linear-gradient(120deg, #172554, #164e63);
    padding: 45px;
    border-radius: 18px;
    border: 1px solid #2563eb;
    margin-bottom: 25px;
">
<p style="color:#67e8f9;font-size:13px;font-weight:bold;letter-spacing:2px;">
MACHINE LEARNING • REAL-TIME ESTIMATION
</p>
<h1 style="color:white;font-size:38px;">
Predict smarter. Deliver faster.
</h1>
<p style="color:#cbd5e1;font-size:17px;">
Estimate food delivery time using delivery, traffic, weather and location information.
</p>
</div>
""")


# ==========================================
# MODEL PERFORMANCE CARDS
# ==========================================

st.markdown("### 📊 Model Performance")

m1, m2, m3, m4 = st.columns(4)

metrics = [
    ("MODEL", "Random Forest", "Tuned Regressor"),
    ("R² SCORE", "0.825", "Test dataset"),
    ("MAE", "3.08 min", "Average absolute error"),
    ("RMSE", "3.86 min", "Prediction error")
]

for col, metric in zip([m1, m2, m3, m4], metrics):

    with col:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">{metric[0]}</div>
            <div class="metric-value">{metric[1]}</div>
            <div class="metric-note">{metric[2]}</div>
        </div>
        """, unsafe_allow_html=True)


st.write("")
st.divider()


# ==========================================
# PREDICTION FORM
# ==========================================

st.markdown("""
<div class="section-heading">
    🚀 Create a Delivery Prediction
</div>

<div class="section-subtitle">
    Enter the details below to estimate delivery duration.
</div>
""", unsafe_allow_html=True)


with st.form("delivery_prediction_form"):

    # DELIVERY PERSON

    with st.container(border=True):

        st.markdown("### 👤 Delivery Person")

        c1, c2, c3, c4 = st.columns(4)

        with c1:
            age = st.number_input(
                "Age", 18, 50, 25
            )

        with c2:
            rating = st.number_input(
                "Rating", 1.0, 5.0, 4.7, step=0.1
            )

        with c3:
            vehicle_condition = st.selectbox(
                "Vehicle Condition", [0, 1, 2]
            )

        with c4:
            multiple_deliveries = st.selectbox(
                "Multiple Deliveries", [0, 1, 2, 3]
            )


    # ENVIRONMENT

    with st.container(border=True):

        st.markdown("### 🌦️ Environmental Conditions")

        c1, c2, c3, c4 = st.columns(4)

        with c1:
            weather = st.selectbox(
                "Weather",
                ['Sunny', 'Cloudy', 'Fog',
                 'Sandstorms', 'Stormy', 'Windy']
            )

        with c2:
            traffic = st.selectbox(
                "Traffic",
                ['Low', 'Medium', 'High', 'Jam']
            )

        with c3:
            festival = st.selectbox(
                "Festival",
                ['No', 'Yes']
            )

        with c4:
            city = st.selectbox(
                "City",
                ['Metropolitan', 'Urban', 'Semi-Urban']
            )


    # ORDER DETAILS

    with st.container(border=True):

        st.markdown("### 🛵 Order Information")

        c1, c2, c3 = st.columns(3)

        with c1:
            order_type = st.selectbox(
                "Order Type",
                ['Meal', 'Snack', 'Drinks', 'Buffet']
            )

        with c2:
            vehicle_type = st.selectbox(
                "Vehicle Type",
                ['motorcycle', 'scooter', 'electric_scooter']
            )

        with c3:
            distance = st.number_input(
                "Distance (km)",
                0.1, 50.0, 5.0
            )


    # LOCATION

    with st.container(border=True):

        st.markdown("### 📍 Location Details")

        c1, c2 = st.columns(2)

        with c1:
            st.markdown("**Restaurant Location**")

            restaurant_lat = st.number_input(
                "Restaurant Latitude",
                value=12.9716,
                format="%.5f"
            )

            restaurant_lon = st.number_input(
                "Restaurant Longitude",
                value=77.5946,
                format="%.5f"
            )

        with c2:
            st.markdown("**Delivery Location**")

            delivery_lat = st.number_input(
                "Delivery Latitude",
                value=12.9352,
                format="%.5f"
            )

            delivery_lon = st.number_input(
                "Delivery Longitude",
                value=77.6245,
                format="%.5f"
            )


    # TIME

    with st.container(border=True):

        st.markdown("### 🕒 Order Timing")

        c1, c2, c3, c4, c5 = st.columns(5)

        with c1:
            day = st.number_input(
                "Day", 1, 31, 15
            )

        with c2:
            month = st.number_input(
                "Month", 1, 12, 12
            )

        with c3:
            weekday = st.number_input(
                "Weekday (Mon=0)", 0, 6, 1
            )

        with c4:
            hour = st.number_input(
                "Hour (0-23)", 0, 23, 14
            )

        with c5:
            is_weekend = st.selectbox(
                "Weekend?", [0, 1]
            )


    st.write("")

    submitted = st.form_submit_button(
        "🚀  GENERATE DELIVERY PREDICTION"
    )


# ==========================================
# PREDICTION
# ==========================================

if submitted:

    input_data = pd.DataFrame([{

        'Delivery_person_Age': age,
        'Delivery_person_Ratings': rating,

        'Restaurant_latitude': restaurant_lat,
        'Restaurant_longitude': restaurant_lon,

        'Delivery_location_latitude': delivery_lat,
        'Delivery_location_longitude': delivery_lon,

        'Weather_conditions': weather,
        'Road_traffic_density': traffic,

        'Vehicle_condition': vehicle_condition,

        'Type_of_order': order_type,
        'Type_of_vehicle': vehicle_type,

        'multiple_deliveries': multiple_deliveries,

        'Festival': festival,
        'City': city,

        'distance_km': distance,

        'Order_day': day,
        'Order_month': month,
        'Order_weekday': weekday,

        'Is_weekend': is_weekend,
        'Order_hour': hour

    }])

    try:

        prediction = model.predict(input_data)[0]

        st.markdown(f"""
        <div class="result-card">

            <div class="result-label">
                🎯 YOUR ESTIMATED DELIVERY TIME
            </div>

            <div class="result-value">
                {prediction:.2f} min
            </div>

            <div class="result-caption">
                Estimated time for your food delivery
            </div>

        </div>
        """, unsafe_allow_html=True)

        st.balloons()

    except Exception as e:

        st.error(f"Prediction error: {e}")


# ==========================================
# FOOTER
# ==========================================

st.html("""
<div style="
    background: linear-gradient(120deg, #172554, #164e63);
    padding: 30px;
    border-radius: 15px;
    text-align: center;
    margin-top: 40px;
    border: 1px solid #2563eb;
">

    <h3 style="color: white;">
        🍔 DeliverEase | AI-Powered Food Delivery Prediction
    </h3>

    <p style="color: #cbd5e1;">
        Developed using Python, Pandas, Scikit-learn and Streamlit
    </p>

    <p style="color: #67e8f9; font-size: 13px;">
        Machine Learning Portfolio Project
    </p>

</div>
""")