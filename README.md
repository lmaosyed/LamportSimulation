# Lamport Mutual Exclusion Simulator

An interactive explanation of distributed mutual exclusion using logical clocks and ordered request queues.

**Stack:** Python 3.12, SimPy, Streamlit.

![Application preview](docs/images/preview.png)

## What you can explore

- Run 2–20 simulated processes with a reproducible random seed.
- Inspect logical-clock and critical-section events directly in the browser.
- Download the event trace; test mutual exclusion and eventual completion across 40 scenarios.

## Quick start

Run from the repository root. Python commands assume Python 3.12; JavaScript projects use Node.js 24. On Windows, activate virtual environments with `.venv\Scripts\activate`.

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

http://localhost:8501

## How it works

Process request → Lamport timestamp → peer replies → critical section → release.

`simulation.py` contains the algorithm; `app.py` renders the controls and trace; `tests/` checks safety, completion, and reproducibility.

## Validate changes

```sh
pip install pytest
python -m pytest -q
```

See [verification notes](docs/VERIFICATION.md) for the checks performed and their boundaries.

## Scope and limitations

This is a teaching model with one request per process, reliable fixed-delay request/reply delivery, and instantaneous release delivery. Network failures, partitions, and repeated concurrent requests are outside its scope.

Local credentials, personal records, uploads, recordings, and generated model/data files are excluded. See [security notes](SECURITY.md) and [contributing](CONTRIBUTING.md).
