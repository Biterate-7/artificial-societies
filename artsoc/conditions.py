"""Learning conditions A-D: what a decision-maker knows, remembers and can access.

Every episode logs an ``info_state`` dict that documents exactly what was available
to the decision-maker. For local agents the learning signal is the realised payoff
normalised by the scenario's payoff scale; for live Claude sessions the same
information is rendered as text (see manual.py).

A  stateless      nothing carries over between episodes
B  raw history    the agent's own past episodes and feedback within the current session
                  (a sliding session of ``session_length`` episodes, then reset)
C  curated memory a capacity-limited memory the agent itself maintains and that persists
                  across all episodes (no raw history)
D  social         no own memory; observes the most recent ``peer_k`` records of other agents
                  in the same condition on the same family (from earlier rounds only)

B vs C is the raw-vs-curated history contrast recommended by the literature review
(cf. the "memory curse" result that longer raw history can change behaviour).
None of these conditions changes model weights; for Claude they are context manipulations only.
"""
from __future__ import annotations

import copy
from dataclasses import dataclass, field

CONDITIONS = ("A", "B", "C", "D")
CONDITION_NAMES = {"A": "stateless", "B": "in-context raw history", "C": "persistent curated memory",
                   "D": "social learning"}


def _update(q: dict, proc: str, r: float, alpha: float) -> None:
    q[proc] = q[proc] + alpha * (r - q[proc])


@dataclass
class LearningState:
    condition: str
    session_length: int = 10
    memory_capacity: int = 5          # families retained in curated memory (C)
    peer_k: int = 3
    alpha: float = 0.3
    history: list = field(default_factory=list)   # B: raw episode records in current session
    memory: dict = field(default_factory=dict)    # C: family -> {proc: value}, insertion-ordered by recency

    def info_state(self, family: str, t: int, prior_q: dict, peer_pool: list | None) -> dict:
        """Build the decision-maker's information for episode t (before deciding)."""
        c = self.condition
        if c == "A":
            return {"type": "stateless", "procedure_values": {}}
        if c == "B":
            if t % self.session_length == 0:
                self.history = []
            q = {}
            for h in self.history:
                if h["r"] is None or h["procedure"] is None:
                    continue
                q.setdefault(h["family"], dict(prior_q))
                _update(q[h["family"]], h["procedure"], h["r"], self.alpha)
            return {"type": "raw_history", "context_episode_ids": [h["episode_id"] for h in self.history],
                    "session_index": t // self.session_length, "procedure_values": q}
        if c == "C":
            mem = copy.deepcopy(self.memory)
            return {"type": "curated_memory", "memory": mem, "procedure_values": mem}
        if c == "D":
            peers = [r for r in (peer_pool or []) if r["family"] == family][-self.peer_k:]
            q = {}
            for r in peers:
                if r["r"] is None or r["procedure"] is None:
                    continue
                q.setdefault(family, dict(prior_q))
                _update(q[family], r["procedure"], r["r"], self.alpha)
            return {"type": "peer_observations",
                    "peers": [{k: r[k] for k in ("agent_id", "t", "episode_id", "procedure", "r")} for r in peers],
                    "procedure_values": q}
        raise ValueError(c)

    def after(self, rec: dict, prior_q: dict) -> None:
        """Update own state after feedback for episode ``rec``."""
        if self.condition == "B":
            self.history.append({k: rec[k] for k in ("episode_id", "family", "procedure", "r")})
        elif self.condition == "C" and rec["r"] is not None and rec["procedure"] is not None:
            f = rec["family"]
            q = self.memory.pop(f, dict(prior_q))
            _update(q, rec["procedure"], rec["r"], self.alpha)
            self.memory[f] = {k: round(v, 2) for k, v in q.items()}  # curated: rounded summary only
            while len(self.memory) > self.memory_capacity:
                self.memory.pop(next(iter(self.memory)))          # forget least recently updated
