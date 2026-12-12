import streamlit as st
from simulation import run_simulation
st.set_page_config(page_title="Lamport Simulator", layout="wide")
st.title("Lamport Distributed Mutual Exclusion")
st.write("Explore how logical clocks, request queues, and replies coordinate access to one shared resource.")
n = st.slider("Number of processes", 2, 20, 3)
seed = st.number_input("Random seed", min_value=0, value=42, step=1)
if st.button("Run simulation", type="primary"):
    events = run_simulation(n, seed)
    st.success(f"All {n} processes completed their critical section.")
    st.dataframe(events, use_container_width=True, hide_index=True)
    st.download_button("Download event log", data="\n".join(str(event) for event in events), file_name="lamport-events.txt")
st.caption("Teaching model: one request per process, reliable delivery, fixed request/reply delay, instantaneous releases. No failures or partitions are modeled.")
