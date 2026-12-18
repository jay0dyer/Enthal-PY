import warnings
from datetime import datetime
from rdkit import Chem
import re

#change formatting to match rdkit for logging
warnings.formatwarning = lambda message, category, filename, lineno, line=None: (
    f"[{datetime.now().strftime('%H:%M:%S')}] WARNING: {message}\n"
)

class SmilesFileHandler:
    def __init__(self):
        pass

    def parseFile(self, filepath):
        # regex to check for vaild smiles
        # less computationally expensive then the full checking of Chem.MolFromSmiles()
        SMILES_REGEX = re.compile(
            r"^(?:Br|Cl|[BCNOPSFIbcnops]|\[[^\[\]]+\]|@@?|[\d%=#\-\+\\/\(\)\.])+$"
        )

        with open(filepath, 'r') as f:
            for lineNum, line in enumerate(f, start=1):
                line = line.strip("\n")
                try:
                    lineValues = line.split(" ")

                    if len(lineValues) != 2:
                        raise ValueError(f"Malformed line: {line}")

                    smiles = lineValues[0]
                    name = lineValues[1]

                    if not SMILES_REGEX.match(smiles) : # if not vaild smiles=
                        raise ValueError(f"Invalid SMILES: {smiles}")
                    if not Chem.MolFromSmiles(smiles): # second check more computationally expensive test
                        raise ValueError(f"Invalid SMILES: {smiles}")

                    yield name, smiles

                except ValueError as e:
                    warnings.warn(f"Dropring line {lineNum} : '{line}' due to :\n     {e}")

    def parseFiles(self):
        pass

if __name__ == "__main__":
    SmiFileHandler = SmilesFileHandler()
    print({name: smiles for name, smiles in SmiFileHandler.parseFile('InputFiles/TestFiles/BeeMovieScript.smi')})
    print({name: smiles for name, smiles in SmiFileHandler.parseFile('InputFiles/TestFiles/TestFile.smi')})

