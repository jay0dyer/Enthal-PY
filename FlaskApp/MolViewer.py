from rdkit.Chem.Draw import rdMolDraw2D
from rdkit.Chem import rdDepictor
import matplotlib as mpl
import matplotlib.colors as colors
from rdkit import Chem

def DisplayMol(mol, res=(1000,1000), DisplayHydrogens=False, SetPreferCoordGen=True):
    mol = mol.EnthalpyMapMol
    if (not(DisplayHydrogens) and (len(mol.GetBonds())>4)):
        mol = Chem.RemoveHs(mol)

    rdDepictor.SetPreferCoordGen(SetPreferCoordGen)
    rdDepictor.Compute2DCoords(mol)
    drawer = rdMolDraw2D.MolDraw2DCairo(res[0],res[1])
    options = drawer.drawOptions()

    #visaul settings
    options.clearBackground = True
    options.continuousHighlight = True


    enthalpies = []
    for bond in mol.GetBonds():
        enthalpies.append(bond.GetDoubleProp("Enthalpy"))

    vmin=(min(enthalpies)-1)
    vmax=max(enthalpies)
    vcenter = (sum(enthalpies) / len(enthalpies))
    if vcenter == vmax:
        vcenter = vcenter - 0.1
    print(vmin, vcenter, vmax)
    #norm = colors.TwoSlopeNorm(vcenter=vcenter, vmin=vmin, vmax=vmax)
    norm = colors.Normalize(vmin=vmin, vmax=vmax)
    colormap = mpl.colormaps['coolwarm_r'] # R means reveresed

    highlight_bonds = []
    highlight_colors = {}

    for bond in mol.GetBonds():
        b_idx = bond.GetIdx()

        if bond.HasProp("Enthalpy"):
            Enthalpy = bond.GetDoubleProp("Enthalpy")
            #print(Enthalpy)

            # Map the float value to an RGB color tuple
            rgba = colormap(norm(Enthalpy))
            rgb_tuple = (rgba[0], rgba[1], rgba[2], 0.8)

            highlight_bonds.append(b_idx)
            highlight_colors[b_idx] = rgb_tuple

    rdMolDraw2D.PrepareAndDrawMolecule(
        drawer,
        mol,
        highlightBonds=highlight_bonds,
        highlightBondColors=highlight_colors
    )
    drawer.FinishDrawing()

    with open("static/styles/output.png", "wb") as f:
        f.write(drawer.GetDrawingText())

