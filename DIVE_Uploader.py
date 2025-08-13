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
    project = Project.get(name="NXDIVE")[0]
except:
    project.add(name="NX_Fusion_DIVE")

stl_dateien = [f for f in os.listdir(cad_dir) if f.endswith(".stl")]
anzahl = len(stl_dateien)

# upload

for i in range(anzahl):
    simulation = project.add_simulation(name=f"Quadrat{i+1}")
    Part = simulation.add_wall_boundary(
    name=f"Quadrat{i+1}",
    filepath=f"{cad_dir}/Part_version{i+1}.stl",
)

# set simulation settings
settings = Settings(
    end_time=1,
    output_time_interval=0.01,
    gravity=[0,0,-9.81],
    particle_diameter=0.6e-3,
)

simulation.update_settings(settings)


# add automated calculation domain
settings = Settings(calc_domain_active=True)

simulation.update_settings(settings)
