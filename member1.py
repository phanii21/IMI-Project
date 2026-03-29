from rdkit import Chem
from rdkit.Chem import Descriptors
import pandas as pd

df = pd.read_csv("base_dataset.csv")

data = []

for smi in df["SMILES"]:
    mol = Chem.MolFromSmiles(smi)

    data.append([
        Descriptors.MolWt(mol),
        Descriptors.ExactMolWt(mol),
        Descriptors.HeavyAtomCount(mol),
        Descriptors.NumValenceElectrons(mol),
        Descriptors.FractionCSP3(mol),

        Descriptors.NumHDonors(mol),
        Descriptors.NumHAcceptors(mol),
        Descriptors.NumHeteroatoms(mol),

        Descriptors.TPSA(mol),
        Descriptors.MolMR(mol),

        Descriptors.NumRotatableBonds(mol),
        Descriptors.RingCount(mol),

        Descriptors.NHOHCount(mol),
        Descriptors.NOCount(mol)
    ])

cols = [
"MolWt","ExactMolWt","HeavyAtoms","ValenceElectrons","FracCSP3",
"HDonors","HAcceptors","Heteroatoms",
"TPSA","MolMR",
"RotBonds","RingCount",
"NHOH","NO"
]

df_out = pd.concat([df, pd.DataFrame(data, columns=cols)], axis=1)
df_out.to_excel("member1.xlsx", index=False)

print("Member 1 Done")
