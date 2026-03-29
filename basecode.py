import pandas as pd

monomers = [
    "CCO","CC(C)O","CC(C#N)","CC(C)(C)C(=O)O","C=CC(=O)O",
    "CCOC(=O)C","C(F)(F)C(F)(F)","CC(F)C(F)","C1=CC=CN=C1","CCN(CC)CC"
]

tails = [
    "O","N","F","Cl","C",
    "CO","CN","CF","OC","NC"
]

samples = []
smiles = []

count = 1

for m in monomers:
    for t in tails:
        smi = m + t
        
        samples.append(f"Polymer_{count}")
        smiles.append(smi)
        
        count += 1

# 🔍 DEBUG CHECK (IMPORTANT)
print("Samples:", len(samples))
print("SMILES:", len(smiles))

# ✅ CREATE DATAFRAME
df = pd.DataFrame({
    "Sample": samples,
    "SMILES": smiles
})

df.to_csv("base_dataset.csv", index=False)

print("✅ 100 unique polymer samples created!")
