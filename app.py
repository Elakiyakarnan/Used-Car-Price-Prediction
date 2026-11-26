
import streamlit as st
import pandas as pd
import joblib

# ----------------------------------
# PAGE CONFIGURATION
# ----------------------------------
st.set_page_config(
    page_title="AUTO VISTA | Car Price AI",
    page_icon="🚘",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ----------------------------------
# LOAD MODEL
# ----------------------------------
@st.cache_resource
def load_model():
    model = joblib.load("car_price_model.pkl")
    columns = joblib.load("model_columns.pkl")
    return model, columns

model, model_columns = load_model()

# ----------------------------------
# CUSTOM CSS
# ----------------------------------
st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.stApp {
    background: #080D18;
    color: #F1F5F9;
    font-family: 'Inter', sans-serif;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 3rem;
    max-width: 1200px;
}

.hero {
    background:
    linear-gradient(90deg,
    rgba(5,10,22,0.96),
    rgba(5,10,22,0.70),
    rgba(5,10,22,0.30)),
    url("https://images.unsplash.com/photo-1503376780353-7e6692767b70?w=1600")
    center/cover;
    padding: 65px 45px;
    border-radius: 22px;
    min-height: 300px;
    display: flex;
    flex-direction: column;
    justify-content: center;
    border: 1px solid #26344F;
    margin-bottom: 30px;
}

.brand-name {
    color: #60A5FA;
    font-size: 15px;
    font-weight: 800;
    letter-spacing: 5px;
}

.hero h1 {
    color: white;
    font-size: clamp(32px, 5vw, 55px);
    font-weight: 800;
    line-height: 1.15;
    margin: 15px 0;
}

.hero p {
    color: #CBD5E1;
    font-size: 16px;
    max-width: 500px;
}

.section-title {
    color: #60A5FA;
    font-size: 23px;
    font-weight: 700;
    margin-top: 15px;
    margin-bottom: 5px;
}

.section-subtitle {
    color: #94A3B8;
    font-size: 14px;
    margin-bottom: 22px;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    background: #101A2B;
    border: 1px solid #263852;
    border-radius: 18px;
    padding: 20px;
}

.stSelectbox label,
.stNumberInput label {
    color: #CBD5E1 !important;
    font-weight: 600 !important;
}

.stSelectbox div[data-baseweb="select"] > div,
.stNumberInput input {
    background: #16243A !important;
    color: white !important;
    border-color: #344968 !important;
    border-radius: 9px !important;
}

.stButton > button {
    background: linear-gradient(90deg, #2563EB, #06B6D4);
    color: white;
    border: none;
    border-radius: 12px;
    height: 52px;
    font-size: 17px;
    font-weight: 700;
    width: 100%;
    transition: 0.3s;
}

.stButton > button:hover {
    background: linear-gradient(90deg, #1D4ED8, #0891B2);
    color: white;
    border: none;
    transform: translateY(-2px);
}

.result-card {
    background: linear-gradient(135deg, #102D4E, #123C5B);
    border: 1px solid #38BDF8;
    border-radius: 18px;
    padding: 30px;
    text-align: center;
    margin-top: 20px;
}

.result-label {
    color: #BAE6FD;
    font-size: 16px;
    font-weight: 600;
}

.result-price {
    color: #67E8F9;
    font-size: clamp(30px, 5vw, 43px);
    font-weight: 800;
    margin: 12px 0;
}

.footer {
    text-align: center;
    color: #64748B;
    font-size: 12px;
    padding: 30px 0 5px;
}

</style>
""", unsafe_allow_html=True)

# ----------------------------------
# HERO SECTION
# ----------------------------------
st.markdown("""
<div class="hero">
    <div class="brand-name">AUTO VISTA</div>
    <h1>Discover Your Car's<br>True Worth.</h1>
    <p>
        Experience intelligent car valuation powered by
        Machine Learning. Get an estimated selling price
        in seconds.
    </p>
</div>
""", unsafe_allow_html=True)

# ----------------------------------
# INPUT SECTION
# ----------------------------------
st.markdown("""
<div class="section-title">🚘 Vehicle Information</div>
<div class="section-subtitle">
Enter your car details to discover its estimated market value.
</div>
""", unsafe_allow_html=True)

with st.container(border=True):

    col1, col2 = st.columns(2)

    with col1:
        km_driven = st.number_input(
            "🛣️ Kilometers Driven",
            min_value=0,
            max_value=1000000,
            value=50000,
            step=1000
        )

        car_age = st.number_input(
            "📅 Car Age (Years)",
            min_value=0,
            max_value=50,
            value=5
        )

        fuel = st.selectbox(
            "⛽ Fuel Type",
            ["CNG", "Diesel", "Electric", "LPG", "Petrol"]
        )

        seller_type = st.selectbox(
            "🏢 Seller Type",
            ["Dealer", "Individual", "Trustmark Dealer"]
        )

    with col2:
        transmission = st.selectbox(
            "⚙️ Transmission",
            ["Automatic", "Manual"]
        )

        owner = st.selectbox(
            "👤 Owner Type",
            [
                "First Owner",
                "Fourth & Above Owner",
                "Second Owner",
                "Test Drive Car",
                "Third Owner"
            ]
        )

        brand = st.selectbox(
            "🏷️ Car Brand",
            [
                "Ambassador", "Audi", "BMW", "Chevrolet",
                "Daewoo", "Datsun", "Fiat", "Force", "Ford",
                "Honda", "Hyundai", "Isuzu", "Jaguar", "Jeep",
                "Kia", "Land", "MG", "Mahindra", "Maruti",
                "Mercedes-Benz", "Mitsubishi", "Nissan",
                "OpelCorsa", "Renault", "Skoda", "Tata",
                "Toyota", "Volkswagen", "Volvo"
            ]
        )

    st.markdown("---")

    predict_button = st.button(
        "✨  PREDICT SELLING PRICE",
        use_container_width=True
    )

# ----------------------------------
# PREDICTION LOGIC
# ----------------------------------
if predict_button:

    input_data = pd.DataFrame(
        0,
        index=[0],
        columns=model_columns
    )

    input_data["km_driven"] = km_driven
    input_data["car_age"] = car_age

    for category, value in [
        ("fuel", fuel),
        ("seller_type", seller_type),
        ("transmission", transmission),
        ("owner", owner),
        ("brand", brand)
    ]:

        column_name = f"{category}_{value}"

        if column_name in model_columns:
            input_data[column_name] = 1

    prediction = model.predict(input_data)[0]

    # ----------------------------------
    # RESULT DISPLAY
    # ----------------------------------
    st.markdown("""
    <div class="section-title">📊 Your Valuation Result</div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="result-card">
        <div class="result-label">
            ESTIMATED CAR SELLING PRICE
        </div>
        <div class="result-price">
            ₹ {prediction:,.2f}
        </div>
        <div style="color:#CBD5E1; font-size:13px;">
            AI-powered price estimation
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.success("Prediction completed successfully!")

    st.info(
        "This is an estimated selling price based on "
        "your trained Machine Learning model. "
        "Actual market prices may vary."
    )

# ----------------------------------
# FOOTER
# ----------------------------------
st.markdown("""
<div class="footer">
    AUTO VISTA · SMART CAR PRICE PREDICTION<br>
    Powered by Machine Learning | Built with Streamlit
</div>
""", unsafe_allow_html=True)

