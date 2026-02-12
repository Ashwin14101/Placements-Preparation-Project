import streamlit as st
import requests
import pandas as pd
from components.sidebar import render_sidebar
render_sidebar()


BASE="http://localhost:8000"

st.set_page_config(page_title="Dashboard", layout="wide")
st.markdown("""
<style>
[data-testid="stSidebarNav"] {display:none;}
</style>
""", unsafe_allow_html=True)

# ---------- STYLE ----------
st.markdown("""
<style>
.card{
    padding:25px;
    border-radius:18px;
    border:1px solid #e5e7eb;
    background:white;
    text-align:center;
}
.metric{
    font-size:34px;
    font-weight:700;
}
.label{
    color:#6b7280;
}
.section{
    font-size:26px;
    font-weight:700;
    margin-top:40px;
    margin-bottom:10px;
}
</style>
""", unsafe_allow_html=True)


# ---------- TITLE ----------
st.title("Analytics Dashboard")
st.caption("Your placement preparation insights")

st.divider()


# ---------- LOAD DATA ----------
try:
    apps=requests.get(f"{BASE}/applications").json()
    exps=requests.get(f"{BASE}/experiences").json()
except:
    st.error("Backend not running")
    st.stop()


# ---------- METRICS ----------
applied=len(apps)
offers=len([a for a in apps if a["status"]=="Offer"])
rejected=len([a for a in apps if a["status"]=="Rejected"])
interviews=len([a for a in apps if a["status"]=="Interview"])


c1,c2,c3,c4=st.columns(4)

with c1:
    st.markdown(f"""
    <div class="card">
        <div class="metric">{applied}</div>
        <div class="label">Applications</div>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown(f"""
    <div class="card">
        <div class="metric">{interviews}</div>
        <div class="label">Interviews</div>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown(f"""
    <div class="card">
        <div class="metric">{offers}</div>
        <div class="label">Offers</div>
    </div>
    """, unsafe_allow_html=True)

with c4:
    st.markdown(f"""
    <div class="card">
        <div class="metric">{rejected}</div>
        <div class="label">Rejected</div>
    </div>
    """, unsafe_allow_html=True)



# ---------- CHART ----------
st.markdown('<div class="section">Application Status</div>', unsafe_allow_html=True)

if len(apps)>0:

    df=pd.DataFrame(apps)

    status_counts=df["status"].value_counts()

    st.bar_chart(status_counts)

else:
    st.info("Add applications to see analytics")



# ---------- EXPERIENCE STATS ----------
st.markdown('<div class="section">Interview Experience Stats</div>', unsafe_allow_html=True)

if len(exps)>0:

    df=pd.DataFrame(exps)

    company_counts=df["company"].value_counts()

    st.bar_chart(company_counts)

else:
    st.info("No experiences added yet")



# ---------- RECENT ACTIVITY ----------
st.markdown('<div class="section">Recent Applications</div>', unsafe_allow_html=True)

if len(apps)>0:

    df=pd.DataFrame(apps)
    st.dataframe(df.tail(5),use_container_width=True)

else:
    st.info("No recent activity")



# ---------- PROGRESS ----------
st.markdown('<div class="section">Placement Progress</div>', unsafe_allow_html=True)

if applied>0:
    progress=offers/applied
else:
    progress=0

st.progress(progress)

st.caption(f"{int(progress*100)}% success rate")



# ---------- FOOTER ----------
st.divider()
st.caption("Placement AI Analytics System")
