import streamlit as st

def render_sidebar():

    with st.sidebar:

        st.markdown("""
        <style>

        [data-testid="stSidebar"]{
            background: linear-gradient(180deg,#ffffff,#f9fafb);
            border-right:1px solid #e5e7eb;
        }

        .logo{
            font-size:24px;
            font-weight:800;
            margin-bottom:25px;
            text-align:center;
        }

        .nav{
            font-size:16px;
            padding:12px;
            border-radius:12px;
            margin-bottom:8px;
        }

        .nav:hover{
            background:#eef2ff;
        }

        </style>
        """, unsafe_allow_html=True)


        # LOGO
        st.markdown('<div class="logo">🎯 Placement AI</div>', unsafe_allow_html=True)

        # MENU
        st.page_link("app.py", label="🏠 Home")
        st.page_link("pages/Applications.py", label="📋 Applications")
        st.page_link("pages/Experiences.py", label="💼 Experiences")
        st.page_link("pages/Mock_Interview.py", label="🤖 Mock Interview")
        st.page_link("pages/Dashboard.py", label="📊 Dashboard")

        st.divider()
        st.caption("AI Career Platform v1.0")
