import NXOpen
import NXOpen.UF
import csv
import os
import shutil
import subprocess

script_dir = os.path.dirname(os.path.realpath(__file__))
output_dir = os.path.join(script_dir, "STLFILES")
uploader_script = os.path.join(script_dir, "DIVE_Uploader.py")
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

def saveFilestl(i) : 

    theSession  = NXOpen.Session.GetSession() 
    workPart = theSession.Parts.Work
    displayPart = theSession.Parts.Display
    markId1 = theSession.SetUndoMark(NXOpen.Session.MarkVisibility.Visible, "Start")
    sTLCreator1 = theSession.DexManager.CreateStlCreator()
    sTLCreator1.AutoNormalGen = True
    sTLCreator1.ChordalTol = 0.080000000000000002
    sTLCreator1.AdjacencyTol = 0.080000000000000002
    sTLCreator1.OutputFile = os.path.join(output_dir, f"Part_version{i}.stl")
    theSession.SetUndoMarkName(markId1, "STL-Export-Dialogfenster")
    body1 = workPart.Bodies.FindObject("EXTRUDE(2)")
    added1 = sTLCreator1.ExportSelectionBlock.Add(body1)
    markId2 = theSession.SetUndoMark(NXOpen.Session.MarkVisibility.Invisible, "STL-Export")
    theSession.DeleteUndoMark(markId2, None)
    markId3 = theSession.SetUndoMark(NXOpen.Session.MarkVisibility.Invisible, "STL-Export")
    sTLCreator1.OutputFile = os.path.join(output_dir, f"Part_version{i}.stl")
    nXObject1 = sTLCreator1.Commit()
    theSession.DeleteUndoMark(markId3, None)
    theSession.SetUndoMarkName(markId1, "STL-Export")
    sTLCreator1.Destroy()
    theSession.CleanUpFacetedFacesAndEdges()


def set_parameters(Breite,Höhe,Länge,BDM):
    session = NXOpen.Session.GetSession() 
    
    
    part = session.Parts.Work

    if BDM >= min(Breite,Höhe,Länge):
        return("Bohrdurchmesser zu Groß")
    
    for expr in part.Expressions:
        if expr.Name == "Breite":
            expr.Value = Breite
        if expr.Name == "Höhe":
            expr.Value = Höhe 
        if expr.Name == "Länge":
            expr.Value = Länge
        if expr.Name == "BDM":
            expr.Value = BDM
    
    session.UpdateManager.DoUpdate(1)


def main():
    session = NXOpen.Session.GetSession()
    script_path = os.path.dirname(os.path.abspath(__file__))
    csv_path = os.path.join(script_path, "parameter.csv")

    rows = []
    with open(csv_path, mode='r', newline='') as csvfile:
        reader = csv.reader(csvfile, delimiter=';')
        header = next(reader)
        # Kopfzeile mit neuer Spalte "Fläche"
        if len(header) < 5:
            header.append("Fläche")
        else:
            header[4] = "Fläche"
        rows.append(header)

        for row in reader:
            # Falls weniger als 5 Spalten, erweitern mit leeren Feldern
            while len(row) < 5:
                row.append("")
            rows.append(row)

    results = [rows[0]]  # Kopfzeile
    
    for i, row in enumerate(rows[1:], start=2):
        
        try:
            # Nur die ersten 4 Spalten als float lesen
            breite = float(row[0])
            hoehe = float(row[1])
            laenge = float(row[2])
            bdm = float(row[3])
        except (ValueError, IndexError):
            area = "Ungültige Eingabe"
        else:   
            set_parameters(breite,hoehe,laenge,bdm)         
            saveFilestl(i-1)
        
    subprocess.run(["python", uploader_script])

   
if __name__ == '__main__':
    main()
