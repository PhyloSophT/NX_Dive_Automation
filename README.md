# NX_FUSION_DIVE_Automation
NX_FUSION_DIVE_Automation is a Python-based tool for automating CAD model updates, batch simulations, and result extraction. It enables fast design iteration and data-driven decision-making in engineering workflows.

Compatible with:

• [Siemens NX](https://plm.sw.siemens.com/de-DE/nx/)  
• [Autodesk Fusion](https://www.autodesk.com/products/fusion-360/personal)  
• [DIVE (Cloud-Based Simulation)](https://dive-solutions.de)    
With minor configuration, this tool can be adapted for other CAD or simulation platforms.

# Key Features
• Automated parameter updates via NX/Open API (Python scripting)  
• Batch model generation from CSV data  
• Parallel simulation using DIVE cloud platform  
• Automatic STL/STEP export for simulation  
• Result extraction and visualization with Paraview  
• Fully automatable optimization pipelines  

# Project Showcase with Siemens NX

The NX Open API can only be accessed inside the program itself, the Term for applicable code is scripts and can be run in the Journal-Manager of NX, while C/C++ are compatible, the code has been written in Python as it lends itself well to automation

<img width="809" height="556" alt="1" src="https://github.com/user-attachments/assets/fc368a17-f521-4452-974f-acdda133accd" />

The most important class For the parameterization are the Expressions, changes in their values are reflected in realtime. In this example the values for the cubes width, length and height has been changed. The Expression window can be opened with STRG + E

<img width="1233" height="546" alt="2" src="https://github.com/user-attachments/assets/0355e533-fdc6-42b2-8305-80d4141887c7" />

We can read a CSV file and apply different parameter groups to our part and save each version separately as a stl file which later can be uploaded to our cloud-based Simulation software. (STEP files are also compatible)

<img width="552" height="207" alt="3" src="https://github.com/user-attachments/assets/5f5aa868-7e4d-43ad-9285-0d7c543b5083" />

https://github.com/user-attachments/assets/1362e9f2-da35-4295-ae2c-a3bee0802c4e

DIVE is a cloudbased simulation Software based in Germany, it can run thousands of complicated high-end simulations at the same time since the computing happens on their servers

<img width="1270" height="711" alt="7" src="https://github.com/user-attachments/assets/c32355d5-7c3e-4e80-a85a-4c6490ccf350" />


While the parameterization runs, other Python files can be run simultaneously with subprocesses, therefore it is possible to simulate during parametrization

<img width="1188" height="548" alt="5" src="https://github.com/user-attachments/assets/e0c407ac-daac-45ae-ace1-c8a68427d62c" />

With these programs, we can establish an automated pipeline for optimization problems and iterative workflows

<img width="1207" height="383" alt="4" src="https://github.com/user-attachments/assets/619f3fa7-4f8c-4506-80a7-b36a53808b00" />

Other than numerical results, visual results can be evaluated in Paraview, with DIVE we can export the simulation results to Paraview with Python automatically. Note that the timesteps are downloaded in zip batches of 1GB to make unzipping and sorting easier, the DIVE_file_extractor.py has been created

https://github.com/user-attachments/assets/386ac23a-b485-4256-a039-62b1fea2b7a6

An Example of an electric polisher filled with water simulated in DIVE

# Optimizations
The implementation of a GUI helps make the program easier to use for its user  
The Project could be expanded with Machine learning or LLM API to reduce computational time done by its user

# Software Stack
• Python 3.13.5+  
• NXOpen API (Python)  
• Autodesk adsk API (Python)  
• DIVE fisherman API  
• Paraview (for visualization)
