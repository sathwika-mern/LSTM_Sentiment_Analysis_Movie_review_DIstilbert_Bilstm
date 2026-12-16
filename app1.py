
import streamlit as st
from src.inference import predict_sentiment, load_artifacts

st.set_page_config(
    page_title="Cinema AI | Sentiment Studio",
    page_icon="🎬",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.stApp {
    background: linear-gradient(135deg, #0b1020, #111827, #17132b);
    color: #f1f5f9;
    font-family: 'Inter', sans-serif;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1200px;
}

#MainMenu, footer, header {
    visibility: hidden;
}

.hero {
    padding: 28px 32px;
    border-radius: 24px;
    background: linear-gradient(120deg, #191d38, #29204a, #172b40);
    border: 1px solid rgba(167,139,250,0.22);
    margin-bottom: 28px;
}

.brand {
    color: #a78bfa;
    font-size: 13px;
    font-weight: 700;
    letter-spacing: 4px;
}

.hero-title {
    font-size: 42px;
    font-weight: 800;
    margin: 12px 0 8px 0;
    color: #ffffff;
}

.hero-sub {
    color: #aab4ca;
    font-size: 15px;
}

.section-title {
    font-size: 21px;
    font-weight: 700;
    color: #f1f5f9;
    margin-bottom: 12px;
}

.info-card {
    background: #171e31;
    border: 1px solid #29344d;
    border-radius: 18px;
    padding: 22px;
    min-height: 115px;
}

.info-label {
    color: #95a2bc;
    font-size: 13px;
}

.info-value {
    font-size: 27px;
    font-weight: 800;
    margin-top: 9px;
    color: #f8fafc;
}

.result-card {
    padding: 28px;
    border-radius: 22px;
    background: #171e31;
    border: 1px solid #303b57;
    text-align: center;
    margin-top: 20px;
}

.positive {
    color: #4ade80;
    font-size: 36px;
    font-weight: 800;
}

.negative {
    color: #fb7185;
    font-size: 36px;
    font-weight: 800;
}

.result-subtitle {
    color: #a0aec0;
    font-size: 14px;
    margin-top: 10px;
}

div.stButton > button {
    background: linear-gradient(90deg, #7c3aed, #4f46e5);
    color: white;
    border: none;
    border-radius: 12px;
    height: 52px;
    font-weight: 700;
    transition: 0.25s;
}

div.stButton > button:hover {
    border: 1px solid #a78bfa;
    color: white;
    transform: translateY(-2px);
}

textarea {
    background-color: #131b2c !important;
    color: white !important;
    border: 1px solid #35415e !important;
    border-radius: 14px !important;
}

textarea:focus {
    border: 1px solid #8b5cf6 !important;
}

div[data-testid="stProgressBar"] > div > div > div {
    background-image: linear-gradient(90deg, #8b5cf6, #22d3ee);
}

hr {
    border-color: #29344d;
}
</style>
""", unsafe_allow_html=True)


# ---------------- LOAD MODEL ----------------
@st.cache_resource
def get_artifacts():
    return load_artifacts()

model, tokenizer = get_artifacts()


# ---------------- HEADER ----------------
st.markdown("""
<div class="hero">
    <div class="brand">AI • NLP • DEEP LEARNING</div>
    <div class="hero-title">Cinema AI 🎬</div>
    <div class="hero-sub">
        Discover the emotion behind every movie review.
        Powered by a trained LSTM deep learning model.
    </div>
</div>
""", unsafe_allow_html=True)


# ---------------- TOP INFO CARDS ----------------
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="info-card">
        <div class="info-label">MODEL ARCHITECTURE</div>
        <div class="info-value">LSTM Network</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="info-card">
        <div class="info-label">DATASET</div>
        <div class="info-value">IMDB Reviews</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="info-card">
        <div class="info-label">TEST ACCURACY</div>
        <div class="info-value">85.88%</div>
    </div>
    """, unsafe_allow_html=True)


st.markdown("<br>", unsafe_allow_html=True)


# ---------------- REVIEW INPUT ----------------
st.markdown('<div class="section-title">✍️ Review Analysis Studio</div>',
            unsafe_allow_html=True)

review = st.text_area(
    "Write your movie review below",
    height=200,
    placeholder="Example: The movie was absolutely amazing! The story was beautiful, the acting was brilliant, and I enjoyed every moment...",
    label_visibility="collapsed"
)

# Review statistics
word_count = len(review.split()) if review.strip() else 0
character_count = len(review) if review.strip() else 0

c1, c2 = st.columns(2)

with c1:
    st.caption(f"📝 Words: {word_count}")

with c2:
    st.caption(f"🔤 Characters: {character_count}")


# ---------------- ANALYZE BUTTON ----------------
analyze = st.button("✨  ANALYZE REVIEW", use_container_width=True)


if analyze:

    if not review.strip():
        st.warning("Please enter a movie review before analyzing.")

    else:
        sentiment, pos_prob, neg_prob = predict_sentiment(
            review, model, tokenizer
        )

        pos_prob = float(pos_prob)
        neg_prob = float(neg_prob)

        st.markdown("---")
        st.markdown('<div class="section-title">📊 Analysis Results</div>',
                    unsafe_allow_html=True)

        if sentiment == "Positive":
            st.markdown(f"""
            <div class="result-card">
                <div style="font-size:50px;">✨😊</div>
                <div class="positive">POSITIVE REVIEW</div>
                <div class="result-subtitle">
                    This review expresses a positive movie experience.
                </div>
            </div>
            """, unsafe_allow_html=True)

        else:
            st.markdown(f"""
            <div class="result-card">
                <div style="font-size:50px;">🎭😞</div>
                <div class="negative">NEGATIVE REVIEW</div>
                <div class="result-subtitle">
                    This review expresses a negative movie experience.
                </div>
            </div>
            """, unsafe_allow_html=True)


        # Probability cards
        st.markdown("<br>", unsafe_allow_html=True)

        p1, p2 = st.columns(2)

        with p1:
            st.markdown("### 🟢 Positive Confidence")
            st.metric("Probability", f"{pos_prob:.2%}")
            st.progress(max(0.0, min(1.0, pos_prob)))

        with p2:
            st.markdown("### 🔴 Negative Confidence")
            st.metric("Probability", f"{neg_prob:.2%}")
            st.progress(max(0.0, min(1.0, neg_prob)))


        # Review details
        with st.expander("🔎 View your analyzed review"):
            st.write(review)

        st.caption(
            "Predictions are generated by your trained LSTM model "
            "using the IMDB movie review dataset."
        )


# ---------------- FOOTER ----------------
st.markdown("""
<hr>
<div style="text-align:center; color:#77839b; font-size:12px;">
    CINEMA AI &nbsp;•&nbsp; LSTM Sentiment Analysis &nbsp;•&nbsp; Deep Learning Project
</div>
""", unsafe_allow_html=True)
