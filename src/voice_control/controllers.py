"""Causal frame decisions, one observation per delivered microphone packet."""
from collections import deque
from functools import lru_cache
from math import exp, log

P1, P0 = .72, .28
FALSE_COST = 18.0
GRID = 100


@lru_cache(maxsize=64)
def table(delay):
    # h=0: natural end clips the exposure; no further cost.
    values = [0.] * (GRID + 1)
    actions = [[False] * (GRID + 1)]
    for h in range(1, 81):
        following, row = [], []
        for i in range(GRID + 1):
            p = i / GRID
            wait = p
            for a, b in ((P1, P0), (1-P1, 1-P0)):
                mass = p*a + (1-p)*b
                k = round(GRID*p*a/mass)
                wait += mass * values[k]
            stop = FALSE_COST*(1-p) + p*min(h, delay)
            row.append(stop < wait)
            following.append(min(stop, wait))
        values = following
        actions.append(row)
    return actions


class Detector:
    def __init__(self, method):
        self.method = method
        self.run = 0
        self.window = deque(maxlen=5)
        self.score = 0.
        self.rejected = False

    def step(self, cue, rtt, remaining):
        self.run = self.run + 1 if cue else 0
        self.window.append(cue)
        self.score += log(P1/P0) * (1 if cue else -1)
        self.score = max(-30, min(30, self.score))
        p = 1/(1+exp(-self.score))
        # Each decision opportunity starts on the first positive VAD frame.
        if self.method in ('A', 'E'):
            stop = self.run >= 3
        elif self.method == 'B':
            stop = len(self.window) == 5 and sum(self.window) >= 4
        elif self.method == 'C':
            self.rejected |= self.score <= -3
            stop = not self.rejected and self.score >= 3
        elif self.method == 'D':
            stop = self.run >= (2 if rtt >= 120 else 3)
        elif self.method in ('F', 'F-blind'):
            delay = round((rtt/2 + 12)/20) if self.method == 'F' else 2
            stop = table(min(35, max(0, delay)))[min(80, max(0, remaining))][round(p*GRID)]
        else:
            raise ValueError(self.method)
        return stop, p
