import streamlit as st
import requests
from components.sidebar import render_sidebar
render_sidebar()


BASE = "http://localhost:8000"

st.set_page_config(page_title="Experiences", layout="wide")

st.markdown("""
<style>
[data-testid="stSidebarNav"] {display:none;}
</style>
""", unsafe_allow_html=True)

# ---------- HEADER ----------
st.title("Interview Experiences")
st.caption("Read and share real interview experiences from students.")

# ---------- FETCH DATA ----------
try:
    data = requests.get(f"{BASE}/experiences").json()
except:
    data = []

# ---------- STATS ----------
c1,c2,c3 = st.columns(3)

c1.metric("Total Experiences", len(data))
c2.metric("Companies", len(set([d["company"] for d in data])) if data else 0)
c3.metric("Roles Covered", len(set([d["role"] for d in data])) if data else 0)

st.divider()

# ---------- FORM ----------
st.subheader("Share Your Experience")

col1,col2 = st.columns(2)

with col1:
    company = st.text_input("Company")
    role = st.text_input("Role")

with col2:
    experience = st.text_area("Experience", height=160)

if st.button("Save Experience", use_container_width=True):

    if company == "" or role == "" or experience == "":
        st.warning("Please fill all fields.")
    else:
        try:
            requests.post(f"{BASE}/experiences", json={
                "company": company,
                "role": role,
                "content": experience
            })
            st.success("Experience saved.")
            st.rerun()
        except:
            st.error("Backend not running.")

st.divider()

# ---------- LIST ----------
st.subheader("Community Experiences")

if len(data)==0:
    st.info("No experiences shared yet.")
else:

    for exp in data[::-1]:

        with st.container():

            st.markdown(f"""
            ### {exp['company']}
            **Role:** {exp['role']}
            """)

            st.write(exp["content"])

            st.markdown("---")
