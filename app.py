import streamlit as st 
import random 
import time

# 1. PAGE CONFIG
st.set_page_config("Soul hub", page_icon="🌐", layout="wide")

# 2. SIDEBAR NAVIGATION
st.sidebar.title("Relationship hub")
mode = st.sidebar.selectbox("SELECT PROTOCOL", 
    [
        "❤️ Love ",
        "🔥 FLAMES Game", 
        "👥 Friendship Bond", 
        "🩸 Blood Relation", 
        "💼 Professional Compatibility", 
        "🎯 Enemy Radar"
    ])

# 3. 7D CYBER EMERALD THEME WITH BACKGROUND IMAGE
bg_img_url = "https://images.unsplash.com/photo-1534796636912-3b95b3ab5986?auto=format&fit=crop&q=80&w=2071"
accent_color = "#66fcf1" 

st.markdown(f"""
    <style>
    .stApp {{
        background: linear-gradient(rgba(11, 12, 16, 0.8), rgba(11, 12, 16, 0.8)), 
                    url("{bg_img_url}");
        background-size: cover;
        background-attachment: fixed;
    }}
    h1, h2, h3, label {{ 
        color: {accent_color} !important; 
        font-family: 'Courier New', Courier, monospace;
        text-shadow: 0px 0px 15px rgba(102, 252, 241, 0.6);
    }}
    div[data-baseweb="input"] {{
        background-color: rgba(0, 0, 0, 0.4) !important;
        border: 1px solid {accent_color} !important;
        border-radius: 5px !important;
    }}
    input {{ color: white !important; }}
    div.stButton > button {{ 
        background: transparent !important; 
        color: {accent_color} !important; 
        font-weight: bold !important;
        border: 2px solid {accent_color} !important;
        border-radius: 10px !important; 
        width: 100%; 
        padding: 15px !important;
        text-transform: uppercase;
        box-shadow: 0px 0px 15px rgba(102, 252, 241, 0.4);
    }}
    div.stButton > button:hover {{
        background: {accent_color} !important;
        color: #0b0c10 !important;
    }}
    .result-box {{ 
        background: rgba(31, 40, 51, 0.4); 
        backdrop-filter: blur(20px); 
        padding: 30px; 
        border-radius: 15px; 
        border: 2px solid {accent_color}; 
        text-align: center; 
        font-size: 28px; 
        color: #ffffff; 
        margin-top: 20px;
    }}
    .poem-box {{ 
        background: rgba(0, 0, 0, 0.6); 
        padding: 25px; 
        border-radius: 10px; 
        margin-top: 20px; 
        font-style: italic; 
        color: #c5c6c7; 
        border-left: 5px solid {accent_color}; 
    }}
    </style>
    """, unsafe_allow_html=True)

# 4. MAIN INTERFACE
st.title(f" {mode}")
st.write("---")

col1, col2 = st.columns(2)
with col1:
    name1 = st.text_input("ENTER_ID_ALPHA").strip()
with col2:
    name2 = st.text_input("ENTER_ID_BETA").strip()

if st.button("Calculate"):
    if name1 and name2:
        combined = name1.lower() + name2.lower()
        random.seed(combined)
        
        with st.spinner('Calibrating Cosmic Frequencies...'):
            time.sleep(1.2)

        if "Love" in mode:
            score = random.randint(10, 100)
            st.markdown(f"<div class='result-box'>LOVE_SYNC_LEVEL: {score}% ❤️</div>", unsafe_allow_html=True)
            img = "https://img.icons8.com/clouds/200/hearts.png" if score > 75 else "https://img.icons8.com/clouds/200/broken-heart.png"
            st.image(img, width=150)
            poem = "“Two hearts met by chance, but stayed by choice.”" if score > 75 else "“In a world full of noise, your heart sounds like peace.”"
            st.markdown(f"<div class='poem-box'><b>7D Meaning:</b> {poem}</div>", unsafe_allow_html=True)
            if score > 75: st.snow()

        elif "FLAMES" in mode:
            flames_res = random.choice(['Friendship', 'Love', 'Affection', 'Marriage', 'Enemy', 'Siblings'])
            st.markdown(f"<div class='result-box'>FLAMES_MAP_RESULT: {flames_res}</div>", unsafe_allow_html=True)
            st.image("https://img.icons8.com/clouds/200/fire-element.png", width=150)
            st.markdown(f"<div class='poem-box'><b>7D Meaning:</b> Analysis indicates a {flames_res} frequency.</div>", unsafe_allow_html=True)

        elif "Friendship" in mode:
            st.markdown("<div class='result-box'>VIBE_STATUS: Chosen Soulmates 🤝</div>", unsafe_allow_html=True)
            st.image("https://img.icons8.com/clouds/200/group-of-projects.png", width=150)
            st.snow()
            st.markdown("<div class='poem-box'><b>Poem:</b> “A bond that doesn't need words, just a shared silence that feels like home.”</div>", unsafe_allow_html=True)

        elif "Blood" in mode:
            st.markdown("<div class='result-box'>BIOMETRIC: DNA Link Detected 🧬</div>", unsafe_allow_html=True)
            st.image("https://img.icons8.com/clouds/200/dna-helix.png", width=150)
            st.markdown("<div class='poem-box'><b>7D Insight:</b> “We don’t choose our blood, but our blood chooses to stand with us.”</div>", unsafe_allow_html=True)

        elif "Professional" in mode:
            score = random.randint(40, 100)
            st.markdown(f"<div class='result-box'>SYNC_EFFICIENCY: {score}% 💻</div>", unsafe_allow_html=True)
            st.image("https://img.icons8.com/clouds/200/working-at-laptop.png", width=150)
            st.markdown("<div class='poem-box'><b>Poem:</b> “Different minds, one direction.”</div>", unsafe_allow_html=True)

        elif "Enemy" in mode:
            st.markdown("<div class='result-box' style='border-color: #ff4b2b; color: #ff4b2b;'>THREAT_LEVEL: HIGH RISK 🚩</div>", unsafe_allow_html=True)
            st.image("https://img.icons8.com/clouds/200/error.png", width=150)
            st.markdown("<div class='poem-box'><b>Warning:</b> “Not every shadow comes from the sun — some come from people.”</div>", unsafe_allow_html=True)

    else:
        st.error("SYSTEM ERROR: INPUT DATA MISSING")

st.caption("🌐 Cyber Connect 7D | Emerald Protocol v7.1")
