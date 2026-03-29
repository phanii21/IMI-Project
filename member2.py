from rdkit import Chem
from rdkit.Chem import Descriptors
import pandas as pd

df = pd.read_csv("base_dataset.csv")

data = []

for smi in df["SMILES"]:
    mol = Chem.MolFromSmiles(smi)

    data.append([
        Descriptors.MolLogP(mol),

        Descriptors.MaxPartialCharge(mol),
        Descriptors.MinPartialCharge(mol),
        Descriptors.MaxAbsPartialCharge(mol),
        Descriptors.MinAbsPartialCharge(mol),

        Descriptors.NumRadicalElectrons(mol),

        Descriptors.NumAliphaticRings(mol),
        Descriptors.NumAromaticRings(mol),
        Descriptors.NumSaturatedRings(mol),

        Descriptors.LabuteASA(mol),

        Descriptors.PEOE_VSA1(mol),
        Descriptors.PEOE_VSA2(mol),
        Descriptors.PEOE_VSA3(mol),
        Descriptors.PEOE_VSA4(mol)
    ])

cols = [
"LogP",
"MaxPC","MinPC","MaxAbsPC","MinAbsPC",
"RadicalElectrons",
"AliphaticRings","AromaticRings","SaturatedRings",
"ASA",
"PEOE1","PEOE2","PEOE3","PEOE4"
]

df_out = pd.concat([df, pd.DataFrame(data, columns=cols)], axis=1)
df_out.to_excel("member2.xlsx", index=False)

print("Member 2 Done")
