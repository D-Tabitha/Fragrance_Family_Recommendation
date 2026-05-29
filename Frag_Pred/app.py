import streamlit as st
import pandas as pd
import joblib

# ==========================================
# LOAD MODEL & ENCODERS
# ==========================================

model = joblib.load("Fragrance_model.pkl")

gender_encoder = joblib.load("gender_encoder.pkl")
personality_encoder = joblib.load("personality_encoder.pkl")
season_encoder = joblib.load("season_encoder.pkl")
occasion_encoder = joblib.load("occasion_encoder.pkl")

mlb = joblib.load("mlb.pkl")

# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="Fragrance Family Predictor",
    page_icon="🌸",
    layout="centered"
)

st.title("🌸 Fragrance Family Predictor")
st.write(
    "Select your fragrance preferences and discover your fragrance families."
)

# ==========================================
# DROPDOWN OPTIONS
# ==========================================

GENDER_OPTIONS = list(gender_encoder.classes_)
PERSONALITY_OPTIONS = list(personality_encoder.classes_)
SEASON_OPTIONS = list(season_encoder.classes_)
OCCASION_OPTIONS = list(occasion_encoder.classes_)

# ==========================================
# SAFE ENCODER
# ==========================================

def safe_encode(encoder, value):

    if value in encoder.classes_:
        return encoder.transform([value])[0]

    return 0

# ==========================================
# USER INPUTS
# ==========================================

gender = st.selectbox(
    "Select Gender",
    GENDER_OPTIONS
)

personality = st.selectbox(
    "Select Scent Personality",
    PERSONALITY_OPTIONS
)

season = st.selectbox(
    "Select Season",
    SEASON_OPTIONS
)

occasion = st.selectbox(
    "Select Occasion",
    OCCASION_OPTIONS
)

# ==========================================
# SLIDERS
# ==========================================

longevity = st.slider(
    "Longevity",
    1,
    10,
    5
)

sillage_projection = st.slider(
    "Sillage Projection",
    1,
    10,
    5
)

sweetness_level = st.slider(
    "Sweetness Level",
    1,
    10,
    5
)

freshness_level = st.slider("Freshness Level",1,10,5)
warmth_level = st.slider("Warmth Level",1,10,5)

# ==========================================
# PREDICT BUTTON
# ==========================================

if st.button("Predict Fragrance Families"):

    input_data = pd.DataFrame({

        "Gender": [
            safe_encode(gender_encoder,gender)],

        "scent_personality": [
            safe_encode(
                personality_encoder,
                personality
            )
        ],

        "season": [
            safe_encode(
                season_encoder,
                season
            )
        ],

        "occasion": [
            safe_encode(
                occasion_encoder,
                occasion
            )
        ],

        "longevity": [longevity],

        "sillage_projection": [
            sillage_projection
        ],

        "sweetness_level": [
            sweetness_level
        ],

        "freshness_level": [
            freshness_level],

        "warmth_level": [
            warmth_level]})

    probabilities = model.predict_proba(input_data)[0]
    results = pd.DataFrame({"Family": mlb.classes_,"Probability": probabilities})

    results = results.sort_values(by="Probability",ascending=False)

    top3 = results.head(3)

    st.success("🌸 Top Predicted Fragrance Families")

    for _, row in top3.iterrows():

        st.write(f"✅ {row['Family']} ({row['Probability']:.0%})")