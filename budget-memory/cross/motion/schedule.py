"""Budget fallback for streams with only TCP positions and previous grip commands."""
from collections import deque
from math import dist, isfinite
from statistics import median


class MotionSchedule:
    def __init__(self, high=512, routine=192):
        self.high, self.routine = high, routine
        self.prev_xyz, self.prev_grip = None, None
        self.history = deque(maxlen=8)

    def choose(self, xyz, last_closed=None, error=False):
        """Only the current measured TCP and an already issued command are available."""
        xyz = tuple(float(v) for v in xyz)
        if len(xyz) != 3 or not all(map(isfinite, xyz)):
            raise ValueError("Expected a finite 3D position")
        if last_closed is not None and type(last_closed) is not bool:
            raise ValueError("Expected bool or None for last_closed")
        notes = []
        if self.prev_xyz is None:
            notes.append("initial")
        else:
            travel = dist(xyz, self.prev_xyz)
            if last_closed is None:
                notes.append("missing_command")
            elif self.prev_grip is not None and last_closed != self.prev_grip:
                notes.append("command_changed")
            if len(self.history) < self.history.maxlen:
                notes.append("warmup")
            elif travel <= 0.5 * median(self.history):
                notes.append("slow")
            self.history.append(travel)
        if error:
            notes.append("execution_error")
        self.prev_xyz, self.prev_grip = xyz, last_closed
        return (self.high if notes else self.routine), notes
