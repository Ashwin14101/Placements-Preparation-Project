import streamlit as st
import requests
from components.sidebar import render_sidebar
render_sidebar()


# ---------------- CONFIG ---------------- #
st.set_page_config(page_title="Placement AI", page_icon="🎯", layout="wide",initial_sidebar_state="expanded"
)

st.markdown("""
<style>
[data-testid="stSidebarNav"] {display:none;}
</style>
""", unsafe_allow_html=True)

BASE_URL = "http://localhost:8000"

# ---------------- API CALLS ---------------- #
def get_applications():
    try:
        return requests.get(f"{BASE_URL}/applications").json()
    except:
        return []

def get_experiences():
    try:
        return requests.get(f"{BASE_URL}/experiences").json()
    except:
        return []

applications = get_applications()
experiences = get_experiences()

# ---------------- CSS ---------------- #
st.markdown("""
<style>

.block-container{
padding-top:1.5rem;
padding-left:3rem;
padding-right:3rem;
}

/* NAVBAR */
.navbar{
display:flex;
justify-content:space-between;
align-items:center;
padding:10px 0;
border-bottom:1px solid #eee;
margin-bottom:30px;
}

/* HERO */
.hero{
font-size:60px;
font-weight:800;
line-height:1.2;
}

.sub{
font-size:18px;
color:#6b7280;
margin-top:10px;
margin-bottom:40px;
}

/* SECTION */
.section{
font-size:26px;
font-weight:700;
margin-top:50px;
margin-bottom:20px;
}

/* CARD */
.card{
padding:25px;
border-radius:16px;
border:1px solid #e5e7eb;
background:white;
transition:0.2s;
}

.card:hover{
transform:translateY(-5px);
box-shadow:0 10px 30px rgba(0,0,0,0.08);
}

/* FOOTER */
.footer{
text-align:center;
color:#9ca3af;
margin-top:70px;
}

</style>
""", unsafe_allow_html=True)

# ---------------- NAVBAR ---------------- #
st.markdown("""
<div class="navbar">

<div style="display:flex;align-items:center;gap:12px">
<img src="https://cdn-icons-png.flaticon.com/512/4712/4712109.png" width="60">
<h2 style="margin:0">Placement AI</h2>
</div>

<div style="display:flex;gap:25px;font-size:16px">
<span>Home</span>
<span>Applications</span>
<span>Mock Interview</span>
<span>Dashboard</span>
</div>

</div>
""", unsafe_allow_html=True)

# ---------------- HERO ---------------- #
st.markdown('<div class="hero">Prepare Smarter.<br>Perform Better.</div>', unsafe_allow_html=True)

st.markdown('<div class="sub">AI-powered platform helping students track applications, practice interviews, and improve performance.</div>', unsafe_allow_html=True)

# CTA BUTTON
st.markdown("""
<div style="text-align:center;margin-bottom:40px">
<button style="
background:#6366f1;
color:white;
padding:14px 30px;
border:none;
border-radius:10px;
font-size:16px;
font-weight:600;
">
Start Preparing →
</button>
</div>
""", unsafe_allow_html=True)

# HERO ICON
st.markdown("""
<div style="text-align:center">
<img src="https://cdn-icons-png.flaticon.com/512/4149/4149653.png" width="200">
</div>
""", unsafe_allow_html=True)

# ---------------- STATS ---------------- #
st.markdown('<div class="section">Your Stats</div>', unsafe_allow_html=True)

c1,c2,c3,c4 = st.columns(4)

c1.metric("Applications", len(applications))
c2.metric("Interviews", 0)
c3.metric("Offers", 0)
c4.metric("Practice Hours", 0)

# ---------------- FEATURES ---------------- #
st.markdown('<div class="section">Platform Features</div>', unsafe_allow_html=True)

col1,col2,col3 = st.columns(3)

col1.markdown("""
<div class="card">
<h4>📄 Application Tracker</h4>
Track applications, deadlines and statuses.
</div>
""", unsafe_allow_html=True)

col2.markdown("""
<div class="card">
<h4>🤖 AI Mock Interviews</h4>
Practice interviews with instant AI feedback.
</div>
""", unsafe_allow_html=True)

col3.markdown("""
<div class="card">
<h4>📊 Analytics Dashboard</h4>
Analyze performance and progress trends.
</div>
""", unsafe_allow_html=True)

# ---------------- DEADLINES ---------------- #
st.markdown('<div class="section">Upcoming Deadlines</div>', unsafe_allow_html=True)
st.info("No deadlines added yet.")

# ---------------- ACTIVITY ---------------- #
st.markdown('<div class="section">Recent Activity</div>', unsafe_allow_html=True)

if len(experiences) == 0:
    st.info("No activity yet.")
else:
    for exp in experiences[:5]:
        st.write("✔", exp["company"], "-", exp["role"])

# ---------------- TIP ---------------- #
st.markdown('<div class="section">Daily Tip</div>', unsafe_allow_html=True)
st.success("Consistency beats intensity. Practice daily.")

# ---------------- FOOTER ---------------- #
st.markdown('<div class="footer">© 2026 Placement AI Platform</div>', unsafe_allow_html=True)
