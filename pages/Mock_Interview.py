import streamlit as st
import requests
import pandas as pd
import time
from components.sidebar import render_sidebar
render_sidebar()


BASE="http://localhost:8000"

st.set_page_config(page_title="Mock Interview", layout="wide")
st.markdown("""
<style>
[data-testid="stSidebarNav"] {display:none;}
</style>
""", unsafe_allow_html=True)

# ---------- SESSION STATE ----------
if "question" not in st.session_state:
    st.session_state.question=None

if "answer" not in st.session_state:
    st.session_state.answer=""

if "feedback" not in st.session_state:
    st.session_state.feedback=None

if "score" not in st.session_state:
    st.session_state.score=None

if "history" not in st.session_state:
    st.session_state.history=[]

if "saved" not in st.session_state:
    st.session_state.saved=[]


# ---------- HEADER ----------
st.title("AI Mock Interview")
st.caption("Practice interviews with AI evaluation")

st.divider()


# ---------- GENERATE QUESTION ----------
col1,col2,col3=st.columns([1,2,1])

with col2:
    if st.button("Generate New Question",use_container_width=True):

        with st.spinner("Generating question..."):

            try:
                res=requests.get(f"{BASE}/mock/question").json()
                st.session_state.question=res["question"]
                st.session_state.feedback=None
                st.session_state.score=None
                st.session_state.answer=""
            except:
                st.error("Backend not running")


# ---------- QUESTION DISPLAY ----------
if st.session_state.question:

    st.subheader("Interview Question")

    st.markdown(
        f"""
        <div style="padding:20px;
                    border-radius:15px;
                    background:#f8fafc;
                    border:1px solid #e5e7eb;
                    font-size:17px;">
        {st.session_state.question}
        </div>
        """,
        unsafe_allow_html=True
    )

    colA,colB=st.columns(2)

    # save question
    if colA.button("Save Question"):
        st.session_state.saved.append(st.session_state.question)
        st.success("Saved!")

    # clear
    if colB.button("Clear Session"):
        st.session_state.question=None
        st.session_state.feedback=None
        st.session_state.score=None
        st.rerun()


    st.divider()

    # ---------- ANSWER BOX ----------
    st.subheader("Your Answer")

    st.session_state.answer = st.text_area(
        "",
        height=200,
        placeholder="Type your answer like real interview..."
    )


    # ---------- EVALUATE ----------
    if st.button("Evaluate Answer",use_container_width=True):

        if st.session_state.answer.strip()=="":
            st.warning("Write answer first")

        else:
            with st.spinner("AI evaluating your answer..."):

                try:
                    res=requests.post(
                        f"{BASE}/mock/evaluate",
                        json={"answer":st.session_state.answer}
                    ).json()

                    st.session_state.feedback=res["feedback"]

                    # fake score parser
                    st.session_state.score=min(10,max(1,len(st.session_state.answer)//50))

                    # store history
                    st.session_state.history.append({
                        "Question":st.session_state.question[:60]+"...",
                        "Score":st.session_state.score,
                        "Time":time.strftime("%H:%M:%S")
                    })

                except:
                    st.error("Evaluation failed")


# ---------- FEEDBACK PANEL ----------
if st.session_state.feedback:

    st.divider()
    st.subheader("AI Feedback")

    col1,col2=st.columns([1,3])

    with col1:
        st.metric("Score",f"{st.session_state.score}/10")
        st.progress(st.session_state.score/10)

    with col2:
        st.success(st.session_state.feedback)


# ---------- SAVED QUESTIONS ----------
if st.session_state.saved:

    st.divider()
    st.subheader("Saved Questions")

    for i,q in enumerate(st.session_state.saved):

        c1,c2=st.columns([6,1])

        c1.write(q)

        if c2.button("Load",key=f"load{i}"):
            st.session_state.question=q
            st.session_state.feedback=None
            st.session_state.score=None
            st.rerun()


# ---------- HISTORY ----------
if st.session_state.history:

    st.divider()
    st.subheader("Attempt History")

    df=pd.DataFrame(st.session_state.history)
    st.dataframe(df,use_container_width=True)
