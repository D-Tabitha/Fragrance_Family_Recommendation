import streamlit as st
import pandas as pd
import joblib
import os
import base64

# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="Fragrance Family Predictor",
    page_icon="🌸",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ============================================================
# FILE PATHS
# ============================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

model = joblib.load(
    os.path.join(BASE_DIR, "Fragrance_model.pkl")
)

gender_encoder = joblib.load(
    os.path.join(BASE_DIR, "gender_encoder.pkl")
)

personality_encoder = joblib.load(
    os.path.join(BASE_DIR, "personality_encoder.pkl")
)

season_encoder = joblib.load(
    os.path.join(BASE_DIR, "season_encoder.pkl")
)

occasion_encoder = joblib.load(
    os.path.join(BASE_DIR, "occasion_encoder.pkl")
)

mlb = joblib.load(
    os.path.join(BASE_DIR, "mlb.pkl")
)

cover_path = os.path.join(BASE_DIR, "cover.jpg")
background_path = os.path.join(BASE_DIR, "background.jpg")
founder_path = os.path.join(BASE_DIR, "founder.jpg")

cover_exists = os.path.exists(cover_path)
background_exists = os.path.exists(background_path)
founder_exists = os.path.exists(founder_path)

# ============================================================
# BASE64 IMAGE FUNCTION
# ============================================================

def get_base64_image(image_path):

    with open(image_path, "rb") as image_file:

        return base64.b64encode(
            image_file.read()
        ).decode()


# ============================================================
# SESSION STATE
# ============================================================

if "page" not in st.session_state:

    st.session_state.page = "🏠 Home"


if "theme" not in st.session_state:

    st.session_state.theme = "Light"


theme = st.session_state.theme


# ============================================================
# THEME COLORS
# ============================================================

if theme == "Light":

    background = "#FFFFFF"

    text_color = "#2B2B2B"

    secondary_text = "#555555"

    card_color = "rgba(255,255,255,0.90)"

    accent = "#8B5E3C"

    nav_color = "rgba(255,255,255,0.92)"

    # --------------------------------------------------------
    # WIDGET COLORS
    # --------------------------------------------------------

    widget_bg = "#FFFFFF"

    widget_text = "#2B2B2B"

    widget_secondary = "#555555"

    widget_border = "#D0D0D0"

    widget_hover = "#F0F0F0"

    widget_active = "#E5E5E5"

    input_placeholder = "#777777"


elif theme == "Dark":

    background = "#111111"

    text_color = "#F5F5F5"

    secondary_text = "#CCCCCC"

    card_color = "rgba(25,25,25,0.92)"

    accent = "#D6A77A"

    nav_color = "rgba(20,20,20,0.94)"

    # --------------------------------------------------------
    # WIDGET COLORS
    # --------------------------------------------------------

    widget_bg = "#1A1A1A"

    widget_text = "#F5F5F5"

    widget_secondary = "#CCCCCC"

    widget_border = "#444444"

    widget_hover = "#252525"

    widget_active = "#303030"

    input_placeholder = "#AAAAAA"


else:

    # ========================================================
    # BLUE THEME
    # ========================================================

    background = "#144B80"

    text_color = "#303030"

    secondary_text = "#E2E8F0"

    card_color = "#144B80"

    accent = "#65B5FF"

    nav_color = "rgba(20,75,128,0.96)"

    # --------------------------------------------------------
    # WIDGET COLORS
    # --------------------------------------------------------

    widget_bg = "#1B5A94"

    # WHITE TEXT FOR BLUE THEME
    widget_text = "#FFFFFF"

    widget_secondary = "#E2E8F0"

    widget_border = "#4D87B5"

    widget_hover = "#246AA8"

    widget_active = "#2B75B4"

    input_placeholder = "#C8D8E8"


# ============================================================
# BACKGROUND IMAGE
# ============================================================

background_css = ""

if background_exists:

    background_base64 = get_base64_image(
        background_path
    )

    background_css = f"""
    .stApp {{
        background-image:
            linear-gradient(
                rgba(0,0,0,0.35),
                rgba(0,0,0,0.35)
            ),
            url("data:image/jpeg;base64,{background_base64}");

        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }}
    """


# ============================================================
# GLOBAL CSS
# ============================================================

st.html(
    f"""
    <style>

    /* ======================================================
       GLOBAL
       ====================================================== */

    * {{
        box-sizing: border-box;
    }}

    html,
    body,
    [data-testid="stAppViewContainer"] {{
        margin: 0 !important;
        padding: 0 !important;
    }}

    {background_css}

    .stApp {{
        background-color: {background} !important;
        color: {text_color} !important;
    }}

    header[data-testid="stHeader"] {{
        display: none;
    }}

    [data-testid="stToolbar"] {{
        display: none;
    }}

    [data-testid="stDecoration"] {{
        display: none;
    }}

    [data-testid="stAppViewContainer"] {{
        padding: 0 !important;
        margin: 0 !important;
    }}

    [data-testid="stAppViewContainer"] > .main {{
        padding: 0 !important;
        margin: 0 !important;
    }}

    .main {{
        padding: 0 !important;
        margin: 0 !important;
    }}

    .block-container {{
        padding-top: 0 !important;
        padding-bottom: 50px !important;
        margin-top: 0 !important;
        max-width: 1400px !important;
    }}


    /* ======================================================
       ALL TEXT
       ====================================================== */

    h1,
    h2,
    h3,
    h4,
    h5,
    h6 {{
        color: {text_color} !important;
    }}

    p,
    li {{
        color: {secondary_text} !important;
        line-height: 1.7;
    }}

    b,
    strong {{
        color: {text_color} !important;
    }}


    /* ======================================================
       COVER
       ====================================================== */

    .cover-container {{
        width: 100%;
        margin: 0;
        padding: 0;
        overflow: hidden;
    }}

    .cover-container img {{
        width: 100%;
        height: auto;
        max-height: 680px;
        object-fit: cover;
        display: block;
        margin: 0;
        padding: 0;
    }}


    /* ======================================================
       NAVIGATION
       ====================================================== */

    .navigation-wrapper {{
        background: {nav_color};
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border-bottom: 1px solid {widget_border};
        padding: 15px 25px;
        margin-bottom: 30px;
    }}

    .nav-title {{
        font-size: 18px;
        font-weight: 700;
        color: {text_color} !important;
        margin-bottom: 10px;
    }}


    /* ======================================================
       BUTTONS
       ====================================================== */

    div.stButton > button {{
        width: 100%;
        min-height: 48px;
        border-radius: 12px;
        font-weight: 600;

        background-color: {widget_bg} !important;
        color: {widget_text} !important;

        border: 1px solid {widget_border} !important;

        transition:
            background-color 0.2s ease,
            border-color 0.2s ease,
            color 0.2s ease;
    }}

    div.stButton > button p {{
        color: {widget_text} !important;
    }}

    div.stButton > button:hover {{
        background-color: {widget_hover} !important;
        border-color: {accent} !important;
        color: {widget_text} !important;
    }}

    div.stButton > button:hover p {{
        color: {widget_text} !important;
    }}

    div.stButton > button:active {{
        background-color: {widget_active} !important;
        color: {widget_text} !important;
    }}


    /* ======================================================
       CONTENT
       ====================================================== */

    .content-section {{
        padding: 35px;
        border-radius: 24px;
        background: {card_color};
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        border: 1px solid {widget_border};
        margin-bottom: 30px;
    }}


    /* ======================================================
       HERO
       ====================================================== */

    .hero-section {{
        padding: 55px 35px;
        border-radius: 24px;
        background: {card_color};
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        border: 1px solid {widget_border};
        margin-bottom: 30px;
        text-align: center;
    }}

    .hero-section h1 {{
        color: {text_color} !important;
        font-size: 42px;
        margin-bottom: 12px;
    }}

    .hero-section p {{
        color: {secondary_text} !important;
        font-size: 18px;
        max-width: 800px;
        margin: auto;
    }}


    /* ======================================================
       INFO CARDS
       ====================================================== */

    .info-card {{
        background: {card_color};
        padding: 30px;
        border-radius: 18px;
        margin: 20px 0;
        border: 1px solid {widget_border};
        backdrop-filter: blur(8px);
        -webkit-backdrop-filter: blur(8px);
    }}

    .info-card h1,
    .info-card h2,
    .info-card h3,
    .info-card h4 {{
        color: {text_color} !important;
    }}

    .info-card p,
    .info-card li {{
        color: {secondary_text} !important;
    }}


    /* ======================================================
       FAMILY CARDS
       ====================================================== */

    .family-card {{
        background: {card_color};
        padding: 28px;
        border-radius: 18px;
        margin: 18px 0;

        border-left: 5px solid {accent};
        border-top: 1px solid {widget_border};
        border-right: 1px solid {widget_border};
        border-bottom: 1px solid {widget_border};

        backdrop-filter: blur(8px);
        -webkit-backdrop-filter: blur(8px);
    }}

    .family-card h2 {{
        color: {text_color} !important;
        margin-top: 0;
    }}

    .family-card p {{
        color: {secondary_text} !important;
    }}


    /* ======================================================
       FOUNDER
       ====================================================== */

    .founder-card {{
        background: {card_color};
        padding: 30px;
        border-radius: 20px;
        border: 1px solid {widget_border};
        backdrop-filter: blur(8px);
        -webkit-backdrop-filter: blur(8px);
    }}

    .founder-card h2,
    .founder-card h3 {{
        color: {text_color} !important;
    }}

    .founder-card p {{
        color: {secondary_text} !important;
    }}

    .founder-image {{
        width: 100%;
        max-width: 400px;
        border-radius: 20px;
        display: block;
        margin: auto;
    }}


    /* ======================================================
       RESULT CARDS
       ====================================================== */

    .result-card {{
        background: {card_color};
        padding: 25px;
        border-radius: 18px;
        margin: 18px 0;
        border: 1px solid {widget_border};
        backdrop-filter: blur(8px);
        -webkit-backdrop-filter: blur(8px);
    }}

    .result-card h1,
    .result-card h2,
    .result-card h3 {{
        color: {text_color} !important;
    }}

    .result-card p,
    .result-card li {{
        color: {secondary_text} !important;
    }}


    /* ======================================================
       SELECTBOX LABEL
       ====================================================== */

    div[data-testid="stSelectbox"] label {{
        color: {widget_text} !important;
    }}

    div[data-testid="stSelectbox"] label p {{
        color: {widget_text} !important;
    }}


    /* ======================================================
       SELECTBOX
       ====================================================== */

    div[data-baseweb="select"] {{
        background-color: transparent !important;
    }}

    div[data-baseweb="select"] > div {{
        background-color: {widget_bg} !important;
        border: 1px solid {widget_border} !important;
        border-radius: 8px !important;
    }}

    div[data-baseweb="select"] > div:hover {{
        border-color: {accent} !important;
    }}

    div[data-baseweb="select"] * {{
        color: {widget_text} !important;
    }}

    div[data-baseweb="select"] span {{
        color: {widget_text} !important;
    }}

    div[data-baseweb="select"] input {{
        color: {widget_text} !important;
        caret-color: {widget_text} !important;
    }}

    div[data-baseweb="select"] input::placeholder {{
        color: {input_placeholder} !important;
        opacity: 1 !important;
    }}

    div[data-baseweb="select"] svg {{
        fill: {widget_text} !important;
    }}


    /* ======================================================
       DROPDOWN POPUP
       ====================================================== */

    div[data-baseweb="popover"] {{
        background-color: {widget_bg} !important;
        color: {widget_text} !important;
    }}

    div[data-baseweb="popover"] > div {{
        background-color: {widget_bg} !important;
        border: 1px solid {widget_border} !important;
    }}

    div[data-baseweb="popover"] * {{
        color: {widget_text} !important;
    }}


    /* ======================================================
       DROPDOWN OPTIONS
       ====================================================== */

    ul[role="listbox"] {{
        background-color: {widget_bg} !important;
        border: 1px solid {widget_border} !important;
    }}

    ul[role="listbox"] li {{
        background-color: {widget_bg} !important;
        color: {widget_text} !important;
    }}

    ul[role="listbox"] li * {{
        color: {widget_text} !important;
    }}

    ul[role="listbox"] li:hover {{
        background-color: {widget_hover} !important;
        color: {widget_text} !important;
    }}

    ul[role="listbox"] li:hover * {{
        color: {widget_text} !important;
    }}

    ul[role="listbox"] li[aria-selected="true"] {{
        background-color: {widget_active} !important;
        color: {widget_text} !important;
    }}

    ul[role="listbox"] li[aria-selected="true"] * {{
        color: {widget_text} !important;
    }}


    /* ======================================================
       SLIDERS
       ====================================================== */

    div[data-testid="stSlider"] label {{
        color: {widget_text} !important;
    }}

    div[data-testid="stSlider"] label p {{
        color: {widget_text} !important;
    }}

    div[data-testid="stSlider"] p {{
        color: {widget_secondary} !important;
    }}

    div[data-testid="stSlider"] [role="slider"] {{
        background-color: {accent} !important;
    }}


    /* ======================================================
       INPUTS
       ====================================================== */

    input,
    textarea {{
        background-color: {widget_bg} !important;
        color: {widget_text} !important;
        border-color: {widget_border} !important;
    }}

    input::placeholder,
    textarea::placeholder {{
        color: {input_placeholder} !important;
        opacity: 1 !important;
    }}


    /* ======================================================
       ALERTS
       ====================================================== */

    [data-testid="stAlert"] {{
        color: {widget_text} !important;
    }}

    [data-testid="stAlert"] p {{
        color: {widget_text} !important;
    }}


    /* ======================================================
       MOBILE
       ====================================================== */

    @media (max-width: 768px) {{

        .hero-section h1 {{
            font-size: 30px;
        }}

        .content-section {{
            padding: 22px;
        }}

        .navigation-wrapper {{
            padding: 12px;
        }}

    }}

    </style>
    """
)


# ============================================================
# COVER IMAGE
# ============================================================

if cover_exists:

    st.html(
        f"""
        <div class="cover-container">
            <img
                src="data:image/jpeg;base64,{get_base64_image(cover_path)}"
            >
        </div>
        """
    )

else:

    st.warning(
        "⚠️ cover.jpg was not found in the app folder."
    )


# ============================================================
# NAVIGATION
# ============================================================

st.html(
    """
    <div class="navigation-wrapper">
        <div class="nav-title">
            🌸 Fragrance Family Predictor
        </div>
    </div>
    """
)

nav1, nav2, nav3, theme_col = st.columns(
    [1, 1, 1, 0.9]
)


with nav1:

    if st.button(
        "⌂  Home",
        use_container_width=True
    ):

        st.session_state.page = "🏠 Home"

        st.rerun()


with nav2:

    if st.button(
        "◉  About THF",
        use_container_width=True
    ):

        st.session_state.page = "🤎 About"

        st.rerun()


with nav3:

    if st.button(
        "✦  Predict",
        use_container_width=True
    ):

        st.session_state.page = "🔮 Predict"

        st.rerun()


with theme_col:

    selected_theme = st.selectbox(
        "Theme",
        [
            "Light",
            "Dark",
            "Blue"
        ],
        index=[
            "Light",
            "Dark",
            "Blue"
        ].index(
            st.session_state.theme
        ),
        label_visibility="collapsed"
    )

    if selected_theme != st.session_state.theme:

        st.session_state.theme = selected_theme

        st.rerun()


# ============================================================
# CURRENT PAGE
# ============================================================

page = st.session_state.page


# ============================================================
# HOME PAGE
# ============================================================

if page == "🏠 Home":

    st.html(
        """
        <div class="hero-section">

            <h1>
                🌸 Fragrance Family Predictor
            </h1>

            <p>
                Discover the fragrance families that best match
                your personality, preferences and lifestyle.
            </p>

        </div>
        """
    )


    st.html(
        """
        <div class="content-section">

            <h2>
                Discover Your Scent
            </h2>

            <p>
                Fragrance is more than simply smelling good.
                The scents we choose can reflect our personality,
                mood, lifestyle and the way we want to be remembered.
            </p>

            <p>
                This fragrance family predictor combines fragrance
                knowledge with machine learning to help you
                understand the scent families that may suit you.
            </p>

            <p>
                When you're ready, head to the
                <b>Predict</b>
                page and discover your fragrance profile.
            </p>

        </div>
        """
    )


# ============================================================
# ABOUT PAGE
# ============================================================

elif page == "🤎 About":

    st.html(
        """
        <div class="hero-section">

            <h1>
                🤎 About Tabitha House of Fragrance
            </h1>

            <p>
                Get to know the brand, the technology behind the
                predictor and the person behind Tabitha House of Fragrance.
            </p>

        </div>
        """
    )


    # ========================================================
    # ABOUT THF
    # ========================================================

    st.header(
        "🤎 About Tabitha House of Fragrance"
    )


    st.html(
        """
        <div class="info-card">

            <p>
                <b>
                    Tabitha House of Fragrance (THF)
                </b>
                is a Nigerian fragrance brand founded in May 2023
                in Ogbomosho, Oyo State.
            </p>

            <p>
                What began as a distribution business for premium
                international fragrances has grown into a
                multi-channel fragrance company, now producing
                its own perfume oils and a signature perfume
                collection.
            </p>

            <p>
                THF is passionate about helping people discover
                fragrances that fit their personality, lifestyle,
                mood and individual expression. Beyond simply
                smelling good, the brand believes fragrance can
                become part of how people present themselves
                and how they are remembered.
            </p>

            <p>
                The Fragrance Family Predictor brings together
                fragrance knowledge and machine learning to make
                scent discovery more personal.
            </p>

        </div>
        """
    )


    # ========================================================
    # ABOUT MODEL
    # ========================================================

    st.header(
        "🤖 About the Fragrance Model"
    )


    st.html(
        """
        <div class="info-card">

            <p>
                The Fragrance Family Predictor is a
                <b>
                    machine learning multi-label classification model
                </b>.
            </p>

            <p>
                A perfume does not always belong to just one
                fragrance family. A fragrance can be floral and
                fruity, woody and amber, or gourmand and fruity
                at the same time.
            </p>

            <p>
                Because fragrances can have multiple
                characteristics, the model identifies several
                fragrance families that may match a user's
                scent profile rather than forcing every user
                into one category.
            </p>

            <p>
                <b>The model considers:</b>
            </p>

            <ul>

                <li>Gender</li>

                <li>Scent Personality</li>

                <li>Season</li>

                <li>Occasion</li>

                <li>Longevity</li>

                <li>Sillage Projection</li>

                <li>Sweetness</li>

                <li>Freshness</li>

                <li>Warmth</li>

            </ul>

            <p>
                The result is then used to create a simple
                fragrance profile, including a primary family,
                secondary family, scent vibe, matching notes and
                fragrance styles you may want to explore less.
            </p>

        </div>
        """
    )


    # ========================================================
    # FRAGRANCE FAMILIES
    # ========================================================

    st.header(
        "🌺 Understanding Fragrance Families"
    )


    st.html(
        """
        <div class="family-card">

            <h2>
                🌸 Floral
            </h2>

            <p>
                Floral fragrances are inspired by the natural
                scent of flowers. They can smell soft, fresh,
                sweet, powdery, creamy or rich depending on the
                flowers used. They are often elegant and expressive.
            </p>

            <p>
                <b>Common notes:</b>
                Rose, Jasmine, Peony, Tuberose, Gardenia,
                Violet, Orange Blossom.
            </p>

        </div>


        <div class="family-card">

            <h2>
                🍋 Citrus
            </h2>

            <p>
                Citrus fragrances are bright, fresh and zesty,
                with the juicy smell of citrus fruits. They often
                feel clean, energetic and uplifting.
            </p>

            <p>
                <b>Common notes:</b>
                Lemon, Orange, Bergamot, Grapefruit,
                Mandarin, Lime, Neroli.
            </p>

        </div>


        <div class="family-card">

            <h2>
                🌿 Fresh
            </h2>

            <p>
                Fresh fragrances are light, clean and refreshing.
                They can remind you of freshly washed skin, cool
                air, green leaves, herbs or a gentle breeze.
            </p>

            <p>
                <b>Common notes:</b>
                Mint, Green Tea, Lavender, Aquatic Notes,
                Cucumber, Green Leaves, Herbs.
            </p>

        </div>


        <div class="family-card">

            <h2>
                🍓 Fruity
            </h2>

            <p>
                Fruity fragrances are inspired by the sweet,
                juicy and sometimes fresh smell of fruits. They
                can be bright and refreshing or sweet and rich.
            </p>

            <p>
                <b>Common notes:</b>
                Strawberry, Peach, Pear, Apple, Cherry,
                Raspberry, Mango, Plum, Passionfruit.
            </p>

        </div>


        <div class="family-card">

            <h2>
                🍰 Gourmand
            </h2>

            <p>
                Gourmand fragrances smell like something delicious.
                They are inspired by desserts, sweet foods and
                edible ingredients and can feel warm, creamy,
                rich and irresistible.
            </p>

            <p>
                <b>Common notes:</b>
                Vanilla, Caramel, Chocolate, Coffee, Praline,
                Marshmallow, Honey, Tonka Bean, Almond.
            </p>

        </div>


        <div class="family-card">

            <h2>
                🪵 Woody
            </h2>

            <p>
                Woody fragrances are built around the warm, earthy
                and natural smell of woods. They can be smooth,
                creamy, dry, smoky or deep.
            </p>

            <p>
                <b>Common notes:</b>
                Sandalwood, Cedarwood, Oud, Vetiver,
                Patchouli, Guaiac Wood, Cashmere Wood.
            </p>

        </div>


        <div class="family-card">

            <h2>
                🧡 Amber
            </h2>

            <p>
                Amber fragrances are warm, rich and deep. They
                often combine sweet, spicy, resinous and woody
                notes to create a luxurious, sensual and mysterious
                character.
            </p>

            <p>
                <b>Common notes:</b>
                Amber, Vanilla, Benzoin, Labdanum, Saffron,
                Cinnamon, Cardamom, Incense, Musk, Tonka Bean.
            </p>

        </div>
        """
    )


    # ========================================================
    # FOUNDER
    # ========================================================

    st.header(
        "👩🏽‍💼 Meet the Founder & CEO"
    )


    founder_col1, founder_col2 = st.columns(
        [1, 1.4]
    )


    with founder_col1:

        if founder_exists:

            st.image(
                founder_path,
                use_container_width=True
            )

        else:

            st.info(
                "Your founder image will appear here once you add "
                "founder.jpg to the app folder."
            )


    with founder_col2:

        st.html(
            """
            <div class="founder-card">

                <h2>
                    Tabitha
                </h2>

                <h3>
                    Founder & CEO, Tabitha House of Fragrance
                </h3>

                <p>
                    Tabitha House of Fragrance was founded from a
                    passion for fragrance and the belief that scent
                    can become a powerful form of personal expression.
                </p>

                <p>
                    Through THF, the goal is to make fragrance
                    discovery more intentional, personal and memorable.
                </p>

                <p>
                    This platform is another expression of that vision,
                    bringing together fragrance knowledge, technology
                    and personalised scent discovery.
                </p>

            </div>
            """
        )


# ============================================================
# PREDICTION PAGE
# ============================================================

elif page == "🔮 Predict":

    st.html(
        """
        <div class="hero-section">

            <h1>
                🔮 Discover Your Fragrance Profile
            </h1>

            <p>
                Tell us what you like and let the model discover
                the fragrance families that best match you.
            </p>

        </div>
        """
    )


    # ========================================================
    # OPTIONS
    # ========================================================

    GENDER_OPTIONS = list(
        gender_encoder.classes_
    )

    PERSONALITY_OPTIONS = list(
        personality_encoder.classes_
    )

    SEASON_OPTIONS = list(
        season_encoder.classes_
    )

    OCCASION_OPTIONS = list(
        occasion_encoder.classes_
    )


    # ========================================================
    # USER INPUTS
    # ========================================================

    col1, col2 = st.columns(2)


    with col1:

        gender = st.selectbox(
            "Select Gender",
            GENDER_OPTIONS
        )

        personality = st.selectbox(
            "Select Scent Personality",
            PERSONALITY_OPTIONS
        )


    with col2:

        season = st.selectbox(
            "Select Season",
            SEASON_OPTIONS
        )

        occasion = st.selectbox(
            "Select Occasion",
            OCCASION_OPTIONS
        )


    st.subheader(
        "✨ Fragrance Characteristics"
    )


    longevity = st.slider(
        "Longevity",
        1,
        10,
        5,
        help=(
            "How long the perfume scent stays "
            "noticeable on your skin."
        )
    )


    sillage_projection = st.slider(
        "Sillage Projection",
        1,
        10,
        5,
        help=(
            "How far the perfume scent travels around you."
        )
    )


    sweetness_level = st.slider(
        "Sweetness Level",
        1,
        10,
        5,
        help=(
            "How much sugary, fruity or dessert-like "
            "the perfume smells."
        )
    )


    freshness_level = st.slider(
        "Freshness Level",
        1,
        10,
        5,
        help=(
            "How clean, bright, airy or refreshing "
            "the perfume feels."
        )
    )


    warmth_level = st.slider(
        "Warmth Level",
        1,
        10,
        5,
        help=(
            "How rich, deep, spicy, woody or cozy "
            "the perfume smells."
        )
    )


    # ========================================================
    # SAFE ENCODER
    # ========================================================

    def safe_encode(
        encoder,
        value
    ):

        if value in encoder.classes_:

            return encoder.transform(
                [value]
            )[0]

        return 0


    # ========================================================
    # PREDICTION
    # ========================================================

    if st.button(
        "🌸 Discover My Fragrance Profile",
        use_container_width=True
    ):

        input_data = pd.DataFrame({

            "Gender": [
                safe_encode(
                    gender_encoder,
                    gender
                )
            ],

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

            "longevity": [
                longevity
            ],

            "sillage_projection": [
                sillage_projection
            ],

            "sweetness_level": [
                sweetness_level
            ],

            "freshness_level": [
                freshness_level
            ],

            "warmth_level": [
                warmth_level
            ]

        })


        probabilities = model.predict_proba(
            input_data
        )[0]


        results = pd.DataFrame({

            "Family": mlb.classes_,

            "Probability": probabilities

        })


        results = results.sort_values(
            by="Probability",
            ascending=False
        )


        top3 = results.head(3)


        primary = top3.iloc[0]["Family"]

        secondary = top3.iloc[1]["Family"]

        third = top3.iloc[2]["Family"]


        # ====================================================
        # FAMILY VIBES
        # ====================================================

        family_vibes = {

            "Floral":
                "Elegant, romantic, soft and beautifully expressive.",

            "Citrus":
                "Bright, energetic, fresh and effortlessly uplifting.",

            "Fresh":
                "Clean, airy, refreshing and easy to wear.",

            "Fruity":
                "Playful, juicy, vibrant and youthful.",

            "Gourmand":
                "Sweet, delicious, cozy and irresistibly inviting.",

            "Woody":
                "Grounded, sophisticated, warm and naturally confident.",

            "Amber":
                "Warm, sensual, rich, mysterious and luxurious."

        }


        # ====================================================
        # NOTES
        # ====================================================

        enjoy_map = {

            "Floral":
                "Rose, jasmine, peony, tuberose, gardenia and soft floral blends.",

            "Citrus":
                "Lemon, orange, bergamot, grapefruit, mandarin, lime and neroli.",

            "Fresh":
                "Mint, green tea, lavender, aquatic notes, cucumber, green leaves and herbs.",

            "Fruity":
                "Strawberry, peach, pear, apple, cherry, raspberry, mango, plum and passionfruit.",

            "Gourmand":
                "Vanilla, caramel, chocolate, coffee, praline, marshmallow, honey, tonka bean and almond.",

            "Woody":
                "Sandalwood, cedarwood, oud, vetiver, patchouli, guaiac wood and cashmere wood.",

            "Amber":
                "Amber, vanilla, benzoin, labdanum, saffron, cinnamon, cardamom, incense, musk and tonka bean."

        }


        # ====================================================
        # AVOID
        # ====================================================

        avoid_map = {

            "Floral":
                "Very dry, heavily smoky or strongly resinous fragrances.",

            "Citrus":
                "Very heavy, dense and intensely sweet fragrances.",

            "Fresh":
                "Very thick, syrupy or heavily resinous fragrances.",

            "Fruity":
                "Very dry, smoky or strongly woody fragrances.",

            "Gourmand":
                "Very sharp, dry or intensely green fragrances.",

            "Woody":
                "Extremely sweet, syrupy or dessert-like fragrances.",

            "Amber":
                "Very light, airy or extremely fresh fragrances."

        }


        # ====================================================
        # RESULTS
        # ====================================================

        st.success(
            "✨ Your Fragrance Profile"
        )


        st.html(
            f"""
            <div class="result-card">

                <h2>
                    🥇 Primary Family: {primary}
                </h2>

                <p>
                    {
                        family_vibes.get(
                            primary,
                            "A distinctive fragrance profile."
                        )
                    }
                </p>

            </div>
            """
        )


        st.html(
            f"""
            <div class="result-card">

                <h2>
                    🥈 Secondary Family: {secondary}
                </h2>

                <p>
                    Your fragrance profile also shows a strong
                    connection with this family, adding another
                    dimension to your overall scent preference.
                </p>

            </div>
            """
        )


        st.html(
            f"""
            <div class="result-card">

                <h2>
                    ✨ Your Scent Vibe
                </h2>

                <p>
                    Your profile leans towards
                    <b>{primary}</b>
                    with a touch of
                    <b>{secondary}</b>.
                </p>

                <p>
                    {
                        family_vibes.get(
                            primary,
                            ""
                        )
                    }
                </p>

            </div>
            """
        )


        st.html(
            f"""
            <div class="result-card">

                <h2>
                    🌸 Notes That Match Your Profile
                </h2>

                <p>
                    You may want to explore fragrances containing:
                </p>

                <p>
                    <b>
                        {
                            enjoy_map.get(
                                primary,
                                ""
                            )
                        }
                    </b>
                </p>

            </div>
            """
        )


        st.html(
            f"""
            <div class="result-card">

                <h2>
                    🚫 Avoid If You Dislike
                </h2>

                <p>
                    You may want to be cautious with:
                </p>

                <p>
                    {
                        avoid_map.get(
                            primary,
                            ""
                        )
                    }
                </p>

            </div>
            """
        )


        st.info(
            f"""
            💡 Based on your answers, start by exploring
            {primary} fragrances, especially those that
            also contain elements of {secondary}.
            """
        )