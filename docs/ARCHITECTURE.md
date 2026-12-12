# Architecture

An interactive explanation of distributed mutual exclusion using logical clocks and ordered request queues.

## Data flow

Process request → Lamport timestamp → peer replies → critical section → release.

## Code map

`simulation.py` contains the algorithm; `app.py` renders the controls and trace; `tests/` checks safety, completion, and reproducibility.

## Boundaries

This is a teaching model with one request per process, reliable fixed-delay request/reply delivery, and instantaneous release delivery. Network failures, partitions, and repeated concurrent requests are outside its scope.
