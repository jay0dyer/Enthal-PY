from flask import Flask, render_template, request
from Database.DBUncompress import uncompressDB
from RBS import EnthalpyMolecule
from MolViewer import DisplayMol
app = Flask(__name__)

@app.route('/')
def Start():
    Smiles = request.args.get('Smiles', '')
    if Smiles == "":
        Smiles = "CC"
    EnthalpyMol = EnthalpyMolecule(Smiles)
    EnthalpyMol.BabyRBS()
    DisplayMol(EnthalpyMol)
    return render_template("home.html", loadingInfo = "Hello ...")

if(__name__ == "__main__"):
    uncompressDB()
    app.run()

