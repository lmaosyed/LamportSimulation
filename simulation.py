import simpy
import random

class Process:
    def __init__(self, env, pid, total_processes, rng=None, events=None):
        self.env = env
        self.pid = pid
        self.clock = 0
        self.queue = []
        self.replies = 0
        self.total_processes = total_processes
        self.processes = []
        self.rng = rng or random.Random()
        self.events = events if events is not None else []

    def set_processes(self, processes):
        self.processes = processes

    def log(self, msg):
        self.events.append({"time": self.env.now, "process": self.pid, "clock": self.clock, "event": msg})

    def request_cs(self):
        yield self.env.timeout(self.rng.randint(1, 5))

        # REQUEST PHASE
        self.clock += 1
        timestamp = self.clock
        self.queue.append((timestamp, self.pid))
        self.replies = 0

        self.log(f"REQUEST CS at {timestamp}")

        # send request to all
        for p in self.processes:
            if p.pid != self.pid:
                self.env.process(p.receive_request(timestamp, self.pid))

        # WAIT PHASE
        while True:
            yield self.env.timeout(1)

            if self.can_enter():
                break

        # ENTER CS
        self.log("ENTER CS")
        yield self.env.timeout(self.rng.randint(2, 4))

        # EXIT CS
        self.log("EXIT CS")

        # RELEASE PHASE
        self.release_cs()

    def can_enter(self):
        self.queue.sort()
        return (
            self.replies == self.total_processes - 1
            and bool(self.queue) and self.queue[0][1] == self.pid
        )

    def receive_request(self, timestamp, sender):
        yield self.env.timeout(1)

        # Lamport clock update
        self.clock = max(self.clock, timestamp) + 1

        self.queue.append((timestamp, sender))
        self.log(f"RECEIVED REQUEST from P{sender}")

        # send reply
        self.env.process(self.send_reply(sender))

    def send_reply(self, to_pid):
        yield self.env.timeout(1)
        self.clock += 1
        self.processes[to_pid].receive_reply(self.clock)
        self.log(f"REPLY sent to P{to_pid}")

    def receive_reply(self, timestamp):
        self.clock = max(self.clock, timestamp) + 1
        self.replies += 1

    def release_cs(self):
        self.clock += 1
        # remove own request
        self.queue = [q for q in self.queue if q[1] != self.pid]

        self.log("RELEASE CS")

        # inform others
        for p in self.processes:
            if p.pid != self.pid:
                p.remove_request(self.pid, self.clock)

    def remove_request(self, pid, timestamp):
        self.clock = max(self.clock, timestamp) + 1
        self.queue = [q for q in self.queue if q[1] != pid]


def run_simulation(n, seed=42):
    """One request per process; reliable delivery and instantaneous releases."""
    if not isinstance(n, int) or not 2 <= n <= 20:
        raise ValueError("Choose between 2 and 20 processes.")
    env = simpy.Environment()
    rng = random.Random(seed)
    events = []
    processes = [Process(env, i, n, rng, events) for i in range(n)]

    for p in processes:
        p.set_processes(processes)

    for p in processes:
        env.process(p.request_cs())

    env.run()
    return events
