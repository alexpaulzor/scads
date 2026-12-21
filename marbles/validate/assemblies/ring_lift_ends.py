"""The ring lift WITH the f68 entry and f69 exit pieces (not cut yet): ring_lift.py's 4 built sections, plus
lift_ends_parts.py's entry piece below section 1 (feed ring, ramp base, rails, guards) and exit piece above section 4,
both lanes, from marbles/parts/ends. Static check only: the dynamic run belongs to ring_lift (the stroke question)."""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("assembly_ring_lift_base", Path(__file__).with_name("ring_lift.py"))
RL = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(RL)


def build():
    a = RL.build(ends=True)
    a.name = "ring_lift_ends"
    return a


NOTES = RL.NOTES + ["Entry (f68) and exit (f69) pieces from marbles/parts/ends (committed with f68/f69, a43e43c). "
                    "The entry piece sits 100 below section 1 and the exit piece on top of section 4, as "
                    "lift_ends_parts.py's stack says; the left lane's parts are turned over."]
