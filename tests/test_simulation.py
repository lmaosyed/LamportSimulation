import pytest
from simulation import run_simulation

@pytest.mark.parametrize("n", [2, 3, 10, 20])
@pytest.mark.parametrize("seed", range(10))
def test_mutual_exclusion_and_eventual_completion(n, seed):
    owner = None
    completed = set()
    for event in run_simulation(n, seed):
        if event["event"] == "ENTER CS":
            assert owner is None
            owner = event["process"]
        elif event["event"] == "EXIT CS":
            assert owner == event["process"]
            completed.add(owner)
            owner = None
    assert owner is None
    assert len(completed) == n

def test_seed_reproduces_trace():
    assert run_simulation(5, 4) == run_simulation(5, 4)

def test_rejects_invalid_process_count():
    with pytest.raises(ValueError):
        run_simulation(0)
