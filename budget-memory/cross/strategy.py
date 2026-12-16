"""Task-independent budget and image resolution. No access to task labels or simulator internals."""
from dataclasses import dataclass
from math import isfinite

@dataclass(frozen=True)
class Mode:
    adaptive: bool
    width: int
    @property
    def size(self):
        return self.width, self.width * 3 // 4

MODES={"fixed640":Mode(False,640), "adaptive640":Mode(True,640),
       "fixed512":Mode(False,512), "adaptive512":Mode(True,512)}
HIGH,ROUTINE=512,192
RESERVE=256

@dataclass(frozen=True)
class Reading:
    positive_cm: float | None
    negative_cm: float | None
    opening: float

    def distance(self):
        return min((abs(x) for x in (self.positive_cm,self.negative_cm)
                    if x is not None and isfinite(x)),default=None)

def previous(action):
    if not action:return None
    try:
        flag,move,rot,g=action.strip().split("|")
        length=float(move.split(",")[-1])
        angle=float(rot.split(",")[-1])
        grip=float(g)
        if not all(map(isfinite,(length,angle,grip))) or not 0<=grip<=1:return None
        return grip,flag=="0" and length==0 and angle==0
    except (AttributeError,ValueError):
        return None

class Schedule:
    """Read the newest observation and the last commanded action, once per request."""
    def __init__(self,mode):
        self.mode=MODES[mode]
        self.last=None
        self.command=None
        self.armed=True

    def choose(self,obs,action="",error=False):
        if not 0<=obs.opening<=1:raise ValueError("expected normalized gripper opening")
        z=obs.distance()
        if z is not None and z>6:self.armed=True
        reasons=[]
        cmd=previous(action)
        if self.last is None:
            reasons.append("initial")
        else:
            before=self.last.distance()
            if error:reasons.append("execution_error")
            if cmd is None:reasons.append("missing_action")
            if z is None:reasons.append("unknown_depth")
            if self.armed and z is not None and z<=4 and (before is None or before>4):
                self.armed=False
                reasons.append("near_entry")
            if abs(round(obs.opening*100)-round(self.last.opening*100))>=8:
                reasons.append("opening_change")
            if cmd and cmd[0]<=.10 and .05<obs.opening<.85:
                reasons.append("partial_closure")
            if cmd and cmd[1] and self.command==cmd:
                reasons.append("repeated_stationary")
        self.last,self.command=obs,cmd
        return (HIGH if reasons or not self.mode.adaptive else ROUTINE),reasons
