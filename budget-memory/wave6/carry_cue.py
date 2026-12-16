"""Wave 6 ablation: a single carry reminder after a requested lift.

Inputs are W4_C's online holding-candidate flag, its previous action command
and the observed execution status. Never use the scorer, object poses or seed.
"""
from math import hypot

REMINDER = (
    "If the banana is held clear of the table, switch from lifting to horizontal "
    "carry. Check the TCP axes in the two external views. When the plate is "
    "clearly far and the path is clear, use a full 6 cm move toward it. "
    "Shorten the move near the plate and correct course if the gap grows."
)


def requested_up_cm(action):
    if not action:
        return 0.0
    fields = action.split('|')
    if len(fields) != 4 or fields[0] != '0':
        return 0.0
    try:
        x,y,z,d = map(float,fields[1].split(','))
    except ValueError:
        return 0.0
    norm = hypot(x,y,z)
    return -z*d/norm if norm>1e-8 and 0<d<=6 else 0.0


class CarryCue:
    def __init__(self):
        self.in_hold = False
        self.sent = False

    def observe(self, candidate, previous_action, previous_error):
        if not candidate:
            self.in_hold = self.sent = False
            return False
        trigger = (self.in_hold and not self.sent and not previous_error
                   and requested_up_cm(previous_action) >= 1.5)
        self.in_hold = True
        self.sent |= trigger
        return trigger
