from params import *
import cadquery as cq

assy = cq.Assembly(name="projector")

def lens_8mm():
    """
    Represents the 8mm focal length lens.
    """
 
    lens = cq.Workplane().circle(12.0).extrude(20.0)

    return lens

assy.add(lens_8mm(),
         name="lens",
         color=cq.Color(0.1, 0.1, 0.1),
         loc=cq.Location((0.0, 0.0, 0.0), (90, 0, 0)))

show_object(assy)
