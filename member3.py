from rdkit import Chem
from rdkit.Chem import Descriptors
import pandas as pd

df = pd.read_csv("base_dataset.csv")

data = []

for smi in df["SMILES"]:
    mol = Chem.MolFromSmiles(smi)

    data.append([
        Descriptors.FpDensityMorgan1(mol),
        Descriptors.FpDensityMorgan2(mol),
        Descriptors.FpDensityMorgan3(mol),

        Descriptors.NumAmideBonds(mol),
        Descriptors.NumSpiroAtoms(mol),
        Descriptors.NumBridgeheadAtoms(mol),

        Descriptors.NumSaturatedHeterocycles(mol),
        Descriptors.NumAromaticHeterocycles(mol),
        Descriptors.NumAliphaticHeterocycles(mol),

        Descriptors.PEOE_VSA5(mol),
        Descriptors.PEOE_VSA6(mol),
        Descriptors.PEOE_VSA7(mol),
        Descriptors.PEOE_VSA8(mol),
        Descriptors.PEOE_VSA9(mol)
    ])

cols = [
"FpD1","FpD2","FpD3",
"AmideBonds","Spiro","Bridgehead",
"SatHeterocycles","AromHeterocycles","AliphHeterocycles",
"PEOE5","PEOE6","PEOE7","PEOE8","PEOE9"
]

df_out = pd.concat([df, pd.DataFrame(data, columns=cols)], axis=1)
df_out.to_excel("member3.xlsx", index=False)

print("Member 3 Done")
