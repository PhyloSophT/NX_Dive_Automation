"""This file acts as the main module for this script."""

import traceback
import adsk.core
import adsk.fusion
# import adsk.cam
import csv
import os
import shutil
import subprocess

script_dir = os.path.dirname(os.path.realpath(__file__))
output_dir = os.path.join(script_dir, "STLFILES")
uploader_script = os.path.join(script_dir, "DIVE_Uploader.py")
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

def saveFilestl(index):
    app = adsk.core.Application.get()
    ui = app.userInterface
    design = adsk.fusion.Design.cast(app.activeProduct)
    root = design.rootComponent

    exportMgr = design.exportManager
    body = root.bRepBodies.item(0)  # Nimm den ersten Körper

    stlOptions = exportMgr.createSTLExportOptions(body, os.path.join(output_dir, f"Body_{index}.stl"))
    stlOptions.meshRefinement = adsk.fusion.MeshRefinementSettings.MeshRefinementMedium
    exportMgr.execute(stlOptions)

def set_parameters(Breite, Höhe, Länge, BDM):
    app = adsk.core.Application.get()
    design = adsk.fusion.Design.cast(app.activeProduct)

    if BDM >= min(Breite, Höhe, Länge):
        return "Bohrdurchmesser zu Groß"

    params = design.allParameters

    def set_model_param(name, value):
        param = params.itemByName(name)
        if param:
            param.expression = str(value)  # Einheit nicht vergessen falls nötig, z.B. "50 mm"

    set_model_param("breite", Breite)
    set_model_param("hoehe", Höhe)
    set_model_param("laenge", Länge)
    set_model_param("bdm", BDM)

    return None

def run(context):
    app = adsk.core.Application.get()
    ui = app.userInterface

    try:
        script_path = os.path.dirname(os.path.abspath(__file__))
        csv_path = os.path.join(script_path, "parameter.csv")

        with open(csv_path, mode='r', newline='') as csvfile:
            reader = csv.reader(csvfile, delimiter=';')
            rows = list(reader)

        header = rows[0]
        if len(header) < 5:
            header.append("Fläche")
        else:
            header[4] = "Fläche"

        for i, row in enumerate(rows[1:], start=1):
            try:
                breite = float(row[0])
                hoehe = float(row[1])
                laenge = float(row[2])
                bdm = float(row[3])
            except Exception:
                ui.messageBox(f"Fehlerhafte Zeile {i+1}")
                continue

            fehler = set_parameters(breite, hoehe, laenge, bdm)
            if fehler:
                ui.messageBox(f"Fehler bei Parametern in Zeile {i+1}: {fehler}")
                continue

            saveFilestl(i)

        subprocess.run(["python", uploader_script])

    except Exception as e:
        ui.messageBox(f"Fehler: {str(e)}\n{traceback.format_exc()}")


    
