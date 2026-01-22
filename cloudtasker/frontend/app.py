import streamlit as st
import requests

st.title("CloudTasker Dashboard")

API = "http://api:8000"

if st.button("Submit Job"):
    name = "demo-job"
    requests.post(f"{API}/jobs", json={"name": name})

jobs = requests.get(f"{API}/jobs").json()

st.subheader("Jobs")
for j in jobs:
    st.write(j)
