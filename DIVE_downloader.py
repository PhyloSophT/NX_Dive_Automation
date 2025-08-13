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

import numpy as np
import os
import subprocess
# setting

## Simulation Definition
# add project and simulation
script_dir = os.path.dirname(os.path.realpath(__file__))
cad_dir = os.path.join(script_dir, "STLFILES")

project = Project()
try:
    project = Project.get(name="Düsen")[0]
except:
    project.add(name="Düsen")
try:
    simulation = project.get_simulations(name="Sim_Ama-4_stab-copy")[0]
except:
    project.add(name="Sim_Ama-4_stab-copy")


simulation.export(
    download_folder=f"{script_dir}/download",
    parts_format="vtu",
    attributes= ['kinematic_viscosity','pressure', 'shear_stress', 'velocity', 'velocity_magnitude','position'],
    output_end=600,
    output_start=0,
    output_step=3
)