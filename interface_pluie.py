"""
Interface Tkinter : prédit s'il pleuvra demain à Bamako.

Le modèle (SVM) a été entraîné et sauvegardé par le notebook
(fichier modele_pluie_bamako.joblib). L'interface le charge simplement,
sans réentraînement.
"""
import os
import tkinter as tk
from tkinter import messagebox

import joblib
import pandas as pd

DOSSIER = os.path.dirname(os.path.abspath(__file__))
FICHIER_MODELE = os.path.join(DOSSIER, "modele_pluie_bamako.joblib")

# Entrées du modèle : uniquement les mesures du jour (pas de donnée de demain)
CHAMPS = [
    ("temp_max", "Température max (°C)", "37.1"),
    ("temp_min", "Température min (°C)", "24.0"),
    ("humidite", "Humidité (%)", "55"),
    ("pression", "Pression (hPa)", "1009.2"),
    ("vent_max", "Vent max (km/h)", "12.0"),
    ("pluie_mm", "Pluie aujourd'hui (mm)", "0.0"),
]
COLONNES = [c for c, _, _ in CHAMPS]


def charger_modele():
    """Charge le SVM sauvegardé par le notebook avec joblib."""
    if not os.path.exists(FICHIER_MODELE):
        raise FileNotFoundError(
            "Modèle introuvable : lance d'abord le notebook jusqu'à la cellule "
            "de sauvegarde pour créer modele_pluie_bamako.joblib."
        )
    return joblib.load(FICHIER_MODELE)


def predire(modele, valeurs):
    """valeurs : dict {nom_colonne: nombre}. Renvoie True s'il pleuvra demain."""
    X = pd.DataFrame([[valeurs[c] for c in COLONNES]], columns=COLONNES)
    return bool(modele.predict(X)[0] == 1)


class Application(tk.Tk):
    def __init__(self, modele):
        super().__init__()
        self.modele = modele
        self.title("Va-t-il pleuvoir demain à Bamako ?")
        self.resizable(False, False)

        tk.Label(self, text="Va-t-il pleuvoir demain à Bamako ?",
                 font=("Arial", 16, "bold")).grid(row=0, column=0, columnspan=2, padx=16, pady=(14, 4))
        tk.Label(self, text="Entre les mesures d'aujourd'hui :",
                 font=("Arial", 11)).grid(row=1, column=0, columnspan=2, padx=16, pady=(0, 10))

        self.entrees = {}
        for i, (cle, libelle, defaut) in enumerate(CHAMPS, start=2):
            tk.Label(self, text=libelle, font=("Arial", 11), anchor="w",
                     width=24).grid(row=i, column=0, padx=(16, 6), pady=4, sticky="w")
            entree = tk.Entry(self, width=12, font=("Arial", 11), justify="right")
            entree.insert(0, defaut)
            entree.grid(row=i, column=1, padx=(6, 16), pady=4)
            self.entrees[cle] = entree

        tk.Button(self, text="Prédire", font=("Arial", 12, "bold"), command=self.prediction,
                  padx=18, pady=6).grid(row=len(CHAMPS) + 2, column=0, columnspan=2, pady=12)

        self.resultat = tk.Label(self, text="", font=("Arial", 14, "bold"), wraplength=360)
        self.resultat.grid(row=len(CHAMPS) + 3, column=0, columnspan=2, padx=16, pady=(0, 16))

    def prediction(self):
        try:
            valeurs = {c: float(e.get().replace(",", ".")) for c, e in self.entrees.items()}
        except ValueError:
            messagebox.showerror("Valeur invalide", "Entre uniquement des nombres (ex. 37.1).")
            return
        if valeurs["humidite"] < 0 or valeurs["humidite"] > 100:
            messagebox.showerror("Valeur invalide", "L'humidité doit être entre 0 et 100 %.")
            return
        if valeurs["temp_min"] > valeurs["temp_max"]:
            messagebox.showerror("Valeur invalide", "La température min ne peut pas dépasser la max.")
            return
        if predire(self.modele, valeurs):
            self.resultat.config(text="Oui, il pleuvra probablement demain (≥ 1 mm).", fg="#1C7293")
        else:
            self.resultat.config(text="Non, il ne devrait pas pleuvoir demain.", fg="#333333")


def main():
    modele = charger_modele()
    Application(modele).mainloop()


if __name__ == "__main__":
    main()
