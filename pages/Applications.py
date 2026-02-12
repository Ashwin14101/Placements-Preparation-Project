import streamlit as st
import requests
from components.sidebar import render_sidebar
render_sidebar()


BASE = "http://localhost:8000"

st.set_page_config(page_title="Applications", layout="wide")

st.markdown("""
<style>
[data-testid="stSidebarNav"] {display:none;}
</style>
""", unsafe_allow_html=True)

# ---------- TITLE ----------
st.title("Applications Tracker")
st.caption("Track and manage all your job applications in one place.")

# ---------- FETCH DATA ----------
try:
    data = requests.get(f"{BASE}/applications").json()
except:
    data = []

# ---------- STATS ----------
col1,col2,col3 = st.columns(3)

col1.metric("Total Applications", len(data))
col2.metric("Interviews", len([d for d in data if d["status"]=="Interview"]))
col3.metric("Offers", len([d for d in data if d["status"]=="Offer"]))

st.divider()

# ---------- FORM ----------
st.subheader("Add New Application")

c1,c2 = st.columns(2)

with c1:
    company = st.text_input("Company")
    role = st.text_input("Role")

with c2:
    status = st.selectbox("Status", ["Applied","OA","Interview","Offer","Rejected"])
    date = st.date_input("Date")

if st.button("Add Application", use_container_width=True):

    if company == "" or role == "":
        st.warning("Please fill all fields.")
    else:
        try:
            requests.post(f"{BASE}/applications", json={
                "company": company,
                "role": role,
                "status": status,
                "date": str(date)
            })
            st.assistant("Application added successfully.")
            st.rerun()
        except:
            st.error("Backend not running.")

# ---------- TABLE ----------
st.divider()
st.subheader("Your Applications")

if len(data)==0:
    st.info("No applications added yet.")
else:
    st.dataframe(data, use_container_width=True)
