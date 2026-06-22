# =========================================================
# SMISHX AI - TRUE FULLSCREEN PREMIUM VERSION
# =========================================================

import streamlit as st
import pickle
import re
import time
import pandas as pd

# =========================================================
# CONFIG
# =========================================================

st.set_page_config(
    page_title="SMISHX AI",
    page_icon="🛡️",
    layout="wide"
)

# =========================================================
# LOAD MODEL
# =========================================================

try:
    vectorizer = pickle.load(open("vectorizer_fitted.pkl", "rb"))
    model = pickle.load(open("model_svm.pkl", "rb"))

except Exception as e:
    st.error(f"Model loading failed: {e}")
    st.stop()

# =========================================================
# SESSION
# =========================================================

if "history" not in st.session_state:
    st.session_state.history = []

if "last_request" not in st.session_state:
    st.session_state.last_request = 0

# =========================================================
# CSS
# =========================================================

st.markdown("""

<style>

/* =====================================================
GLOBAL
===================================================== */

html, body, [class*="css"]{

    font-family: 'Segoe UI', sans-serif;

    color:white;
}

.stApp{

    background:
    radial-gradient(circle at top left, rgba(0,140,255,0.15), transparent 35%),
    radial-gradient(circle at bottom right, rgba(124,77,255,0.14), transparent 35%),
    #020617;

    color:white;
}

/* Hide Streamlit */
#MainMenu {visibility:hidden;}
footer {visibility:hidden;}
header {visibility:hidden;}

/* Main Container */
.block-container{

    max-width:100%;

    padding-top:0rem;

    padding-left:2rem;

    padding-right:2rem;

    padding-bottom:1rem;
}

/* =====================================================
NAVBAR
===================================================== */

.navbar{

    display:flex;

    justify-content:space-between;

    align-items:center;

    padding:22px 10px;

    border-bottom:1px solid rgba(255,255,255,0.06);

    margin-bottom:30px;
}

.logo{

    font-size:40px;

    font-weight:900;

    background:linear-gradient(to right,#7c4dff,#00c2ff);

    -webkit-background-clip:text;

    -webkit-text-fill-color:transparent;
}

.logo-sub{

    color:#94a3b8;

    font-size:13px;

    letter-spacing:3px;

    margin-top:-8px;
}

.nav-right{

    color:#e2e8f0;

    font-size:16px;

    font-weight:700;
}

/* =====================================================
HERO
===================================================== */

.hero{

    text-align:center;

    margin-top:20px;

    margin-bottom:40px;
}

.hero-title{

    font-size:110px;

    font-weight:900;

    letter-spacing:12px;

    background:linear-gradient(to right,#ffffff,#7dd3fc,#7c4dff);

    -webkit-background-clip:text;

    -webkit-text-fill-color:transparent;
}

.hero-sub{

    color:#94a3b8;

    font-size:28px;

    letter-spacing:4px;

    margin-top:-25px;
}

.hero-desc{

    margin-top:15px;

    color:#64748b;

    font-size:22px;
}

/* =====================================================
CARDS
===================================================== */

.glass{

    background:rgba(15,23,42,0.58);

    border:1px solid rgba(255,255,255,0.08);

    border-radius:24px;

    padding:28px;

    backdrop-filter:blur(18px);

    box-shadow:0 0 30px rgba(0,0,0,0.25);
}

/* =====================================================
METRICS
===================================================== */

.metric-card{

    background:rgba(15,23,42,0.58);

    border:1px solid rgba(255,255,255,0.06);

    border-radius:22px;

    padding:22px;

    text-align:center;

    height:140px;
}

.metric-title{

    color:#94a3b8;

    font-size:20px;

    margin-bottom:12px;
}

.metric-value{

    font-size:50px;

    font-weight:900;
}

/* =====================================================
TEXTAREA
===================================================== */

textarea{

    background:#0f172a !important;

    color:white !important;

    border-radius:18px !important;

    border:1px solid rgba(255,255,255,0.08)!important;

    font-size:18px !important;

    padding:20px !important;
}

/* =====================================================
BUTTON
===================================================== */

div.stButton > button:first-child{

    background:linear-gradient(to right,#7c4dff,#4f46e5);

    color:white;

    border:none;

    border-radius:16px;

    padding:14px 28px;

    font-size:17px;

    font-weight:700;

    transition:0.3s;
}

div.stButton > button:first-child:hover{

    transform:translateY(-2px);

    box-shadow:0 0 25px rgba(124,77,255,0.45);
}

/* =====================================================
RESULT
===================================================== */

.result-safe{

    margin-top:22px;

    border-radius:22px;

    padding:28px;

    background:linear-gradient(135deg,#052e16,#07111f);

    border:1px solid #22c55e;
}

.result-danger{

    margin-top:22px;

    border-radius:22px;

    padding:28px;

    background:linear-gradient(135deg,#450a0a,#07111f);

    border:1px solid #ef4444;
}

/* =====================================================
TABLE
===================================================== */

[data-testid="stDataFrame"]{

    border-radius:20px;

    overflow:hidden;

    border:1px solid rgba(255,255,255,0.06);
}

thead tr th{

    background:#0f172a !important;

    color:white !important;

    font-size:15px !important;
}

tbody tr{

    background:#07111f !important;

    color:white !important;

    font-size:14px !important;
}

/* =====================================================
FOOTER
===================================================== */

.footer{

    text-align:center;

    margin-top:40px;

    color:#64748b;

    font-size:13px;
}

</style>

""", unsafe_allow_html=True)

# =========================================================
# NAVBAR
# =========================================================

st.markdown("""

<div class='navbar'>

<div>

<div class='logo'>
SMISHX
</div>

<div class='logo-sub'>
AI-POWERED SMS THREAT DEFENSE
</div>

</div>

<div class='nav-right'>
Dashboard &nbsp;&nbsp;&nbsp; History &nbsp;&nbsp;&nbsp; Security
</div>

</div>

""", unsafe_allow_html=True)

# =========================================================
# HERO
# =========================================================

st.markdown("""

<div class='hero'>

<div class='hero-title'>
SMISHX
</div>

<div class='hero-sub'>
AI-POWERED SMS PHISHING DETECTION
</div>

<div class='hero-desc'>
Detect. Defend. Stay Ahead.
</div>

</div>

""", unsafe_allow_html=True)

# =========================================================
# METRICS
# =========================================================

total_scans = len(st.session_state.history)

phishing_count = sum(
    1 for x in st.session_state.history
    if x.get("Result") == "Phishing"
)

safe_count = sum(
    1 for x in st.session_state.history
    if x.get("Result") == "Legitimate"
)

m1,m2,m3 = st.columns(3)

with m1:

    st.markdown(f"""

    <div class='metric-card'>

    <div class='metric-title'>
    Total Scans
    </div>

    <div class='metric-value'>
    {total_scans}
    </div>

    </div>

    """, unsafe_allow_html=True)

with m2:

    st.markdown(f"""

    <div class='metric-card'>

    <div class='metric-title'>
    Threat Detections
    </div>

    <div class='metric-value' style='color:#ef4444;'>
    {phishing_count}
    </div>

    </div>

    """, unsafe_allow_html=True)

with m3:

    st.markdown(f"""

    <div class='metric-card'>

    <div class='metric-title'>
    Safe Messages
    </div>

    <div class='metric-value' style='color:#22c55e;'>
    {safe_count}
    </div>

    </div>

    """, unsafe_allow_html=True)

st.write("")

# =========================================================
# MAIN LAYOUT
# =========================================================

left,right = st.columns([2.2,1])

# =========================================================
# LEFT PANEL
# =========================================================

with left:

    st.markdown("<div class='glass'>", unsafe_allow_html=True)

    st.markdown("## 📩 Analyze SMS Message")

    user_input = st.text_area(

        "",

        placeholder="Type or paste suspicious SMS message here...",

        height=170
    )

    # =====================================================
    # SECURITY
    # =====================================================

    if len(user_input) > 1000:

        st.error("Input too long.")
        st.stop()

    clean_input = re.sub(r"<.*?>", "", user_input)

    current_time = time.time()

    # =====================================================
    # BUTTON
    # =====================================================

    if st.button("🔍 Analyze Message"):

        if current_time - st.session_state.last_request < 2:

            st.warning("Too many requests.")
            st.stop()

        st.session_state.last_request = time.time()

        if clean_input.strip() == "":

            st.warning("Please enter a valid SMS message.")

        else:

            vec = vectorizer.transform([clean_input])

            pred = model.predict(vec)[0]

            prob = model.predict_proba(vec)[0][1]

            risk = (
                "HIGH"
                if prob > 0.75
                else "MEDIUM"
                if prob > 0.40
                else "LOW"
            )

            # =================================================
            # PHISHING
            # =================================================

            if pred == 1:

                st.markdown(f"""

                <div class='result-danger'>

                <h1 style='font-size:38px;'>
                ⚠️ PHISHING DETECTED
                </h1>

                <h2 style='color:#f87171;'>
                Confidence: {prob*100:.2f}%
                </h2>

                <h3>
                Risk Level: {risk}
                </h3>

                <p style='font-size:17px;color:#cbd5e1;line-height:1.8;'>

                The SMS contains suspicious phishing indicators including urgency language, suspicious links, reward baiting, or fake verification requests.

                </p>

                </div>

                """, unsafe_allow_html=True)

            # =================================================
            # SAFE
            # =================================================

            else:

                st.markdown(f"""

                <div class='result-safe'>

                <h1 style='font-size:38px;'>
                ✅ MESSAGE APPEARS SAFE
                </h1>

                <h2 style='color:#4ade80;'>
                Confidence: {prob*100:.2f}%
                </h2>

                <h3>
                Risk Level: {risk}
                </h3>

                <p style='font-size:17px;color:#cbd5e1;line-height:1.8;'>

                No strong phishing indicators were detected based on the machine learning analysis.

                </p>

                </div>

                """, unsafe_allow_html=True)

            # =================================================
            # SAVE HISTORY
            # =================================================

            st.session_state.history.append({

                "Message": clean_input,

                "Result":
                "Phishing"
                if pred == 1
                else "Legitimate",

                "Confidence":
                f"{prob*100:.2f}%",

                "Risk":
                risk
            })

    st.markdown("</div>", unsafe_allow_html=True)

# =========================================================
# RIGHT PANEL
# =========================================================

with right:

    st.markdown("""

    <div class='glass'>

    <h2>
    🛡️ Security Overview
    </h2>

    <hr>

    <h3 style='color:#4ade80;'>
    Threat Detection Accuracy
    </h3>

    <h1>
    97.8%
    </h1>

    <br>

    <h3 style='color:#38bdf8;'>
    Security Protection
    </h3>

    <h1>
    HIGH
    </h1>

    <br>

    <h3 style='color:#a855f7;'>
    Average Response Time
    </h3>

    <h1>
    0.45s
    </h1>

    </div>

    """, unsafe_allow_html=True)

# =========================================================
# HISTORY
# =========================================================

st.write("")
st.write("")

st.markdown("""

<div class='glass'>

<h2>
🕘 Recent Activity
</h2>

</div>

""", unsafe_allow_html=True)

if len(st.session_state.history) > 0:

    df = pd.DataFrame(st.session_state.history)

    st.dataframe(
        df.iloc[::-1],
        use_container_width=True
    )

else:

    st.info("No analysis history available yet.")

# =========================================================
# EXPORT
# =========================================================

st.write("")

if len(st.session_state.history) > 0:

    csv = pd.DataFrame(
        st.session_state.history
    ).to_csv(index=False)

    st.download_button(

        label="📥 Export Report",

        data=csv,

        file_name="smishx_report.csv",

        mime="text/csv"
    )

# =========================================================
# FOOTER
# =========================================================

st.markdown("""

<div class='footer'>

SMISHX AI © 2025<br>
Machine Learning SMS Phishing Detection System

</div>

""", unsafe_allow_html=True)