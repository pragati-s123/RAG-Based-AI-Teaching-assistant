"""Streamlit interface. Run with: streamlit run app.py"""
import os

import joblib
import requests
import streamlit as st

from rag_utils import answer, mmss

VIDEO_DIR = "rag_sample-videos"


@st.cache_resource  # load the embeddings once, not on every click
def load_data():
    return joblib.load("embeddings.joblib")


def find_video(number):
    if os.path.isdir(VIDEO_DIR):
        for name in os.listdir(VIDEO_DIR):
            parts = name.split(" [")[0].split(" #")
            if len(parts) > 1 and parts[1] == str(number):
                return os.path.join(VIDEO_DIR, name)
    return None


st.title("AI Teaching Assistant")
question = st.text_input("Ask a question about the lectures")

if st.button("Ask") and question.strip():
    st.session_state.pop("play", None)
    st.session_state.pop("result", None)
    try:
        with st.spinner("Searching the lectures..."):
            st.session_state.result = answer(load_data(), question.strip())
    except FileNotFoundError:
        st.error("embeddings.joblib not found. Run preprocessed_json.py first.")
    except requests.RequestException as error:
        st.error(f"Could not get a reply from Ollama. Is it running? ({error})")

if "result" in st.session_state:  # keeps the answer when a button is clicked
    text, best = st.session_state.result
    st.write(text)
    if "could not find" not in text.lower():
        st.subheader("Watch in the lecture")
        for i, r in enumerate(best.head(3).itertuples()):
            if st.button(f"Lecture {r.number}: {r.title} at {mmss(r.start)}", key=f"src{i}"):
                st.session_state.play = (r.number, int(r.start))

if "play" in st.session_state:
    number, start = st.session_state.play
    video = find_video(number)
    if video:
        st.video(video, start_time=start)
    else:
        st.info(f"Put the video of lecture {number} in the {VIDEO_DIR} folder to play it.")
