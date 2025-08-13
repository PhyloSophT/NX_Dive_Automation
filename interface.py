import os
import tkinter as tk
from tkinter import ttk
from main import createstl, deletestl

cad_dir = "Nozzles"

class NozzleSelector(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Nozzle Selector")
        self.geometry("400x600")
        
        self.nozzles = [f for f in os.listdir(cad_dir) if f.endswith(".stl")]
        self.check_vars = {}

        ttk.Label(self, text="Wähle Düsen für die Simulation:", font=("Arial", 12)).pack(pady=10)

        frame = ttk.Frame(self)
        frame.pack(fill=tk.BOTH, expand=True)

        canvas = tk.Canvas(frame)
        scrollbar = ttk.Scrollbar(frame, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)

        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        for file in self.nozzles:
            var = tk.BooleanVar(value=False)
            cb = ttk.Checkbutton(scrollable_frame, text=file, variable=var)
            cb.pack(anchor="w", padx=10)
            self.check_vars[file] = var

        ttk.Button(self, text="Apply", command=self.apply_selection).pack(pady=20)

    def apply_selection(self):
        for file, var in self.check_vars.items():
            if var.get():
                createstl(file)
            else:
                deletestl(file)
        print("Auswahl angewendet.")

if __name__ == "__main__":
    app = NozzleSelector()
    app.mainloop()