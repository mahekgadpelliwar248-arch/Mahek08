import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.title("🎬 Movie Management System")

st.subheader("🎥 All Movies")

response = requests.get(f"{API_URL}/movies")

if response.status_code == 200:
    movies = response.json()

    if movies:
        for movie in movies:
            st.write(f"🎬 {movie}")
    else:
        st.info("No movies added yet.")

else:
    st.error("FastAPI backend se connection nahi ho raha.")