from fisherman import (
FluidMaterial,
Project,
Simulation,
Settings
#     # Unit,
#     # OpenBoundary,
#     # OpenBoundaryDirection,
#     # OpenBoundaryType,
#     # ShapeType,
#     # Shifting,
#     # BoundaryMaterial,
#     # Colors,
#     # RotationPeriodicBoundary,
#     # TranslationPeriodicBoundary,
#     # Cube,
#     # Cylinder,
#     # RefinementZone,
)
import time
import numpy as np
import os
import subprocess
import tkinter


v_max = 10 # dummy value to be replace with config file
gap_min = 0.005 # in m, dummy value to be replace with config file

# setting

## Simulation Definition
# add project and simulation
script_dir = os.path.dirname(os.path.realpath(__file__))
cad_dir = os.path.join(script_dir, "Nozzles")

project = Project()
try:
    project = Project.get(name="INTERFACE")[0]
except:
    project.add(name="INTERFACE")

stl_dateien = [f for f in os.listdir(cad_dir) if f.endswith(".stl")]
anzahl = len(stl_dateien)

try:
    simulation = project.get_simulations(name="DUESEN")[0]
except:
    simulation = project.add_simulation(name="DUESEN")

def createstl(file):
    try:
        Part = simulation.add_wall_boundary(
        name=f"{file}",
        filepath=f"{cad_dir}/{file}"
        )
    except:
        pass

def deletestl(file):
    try:
        simulation.delete_file(f"{cad_dir}/{file}")
    except:
        pass
    
# set simulation settings
settings = Settings(
    end_time=1,
    output_time_interval=0.2,
    speed_of_sound=v_max*12,
    gravity=[0,0,-9.81],
    particle_diameter=gap_min/7.5,
)

simulation.update_settings(settings)

settings = Settings(calc_domain_active=True)
simulation.update_settings(settings)