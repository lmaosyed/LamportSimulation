import streamlit as st
from simulation import run_simulation
import sys

st.title("Lamport Distributed Mutual Exclusion")

n = st.slider("Number of Processes", 2, 10, 3)

if st.button("Run Simulation"):
    st.write("Check terminal output for logs 👇")
    run_simulation(n)