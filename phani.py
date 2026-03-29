#1st code

import pandas as pd

samples = [
"PEO_LiTFSI","PEO_LiPF6","PEO_LiClO4","PEO_LiBF4","PEO_LiAsF6",
"PAN_LiTFSI","PAN_LiPF6","PAN_LiClO4","PAN_LiBF4","PAN_LiAsF6",
"PMMA_LiTFSI","PMMA_LiPF6","PMMA_LiClO4","PMMA_LiBF4","PMMA_LiAsF6",
"PVDF_LiTFSI","PVDF_LiPF6","PVDF_LiClO4","PVDF_LiBF4","PVDF_LiAsF6",
"PVP_LiTFSI","PVP_LiPF6","PVP_LiClO4","PVP_LiBF4","PVP_LiAsF6",

"PEO_PVDF_LiTFSI","PEO_PVDF_LiPF6","PEO_PMMA_LiClO4","PEO_PAN_LiBF4","PEO_PVP_LiTFSI",
"PAN_PMMA_LiClO4","PAN_PVDF_LiPF6","PMMA_PVDF_LiTFSI","PMMA_PVP_LiBF4","PVDF_PVP_LiClO4",
"PEO_PAN_LiTFSI","PEO_PMMA_LiPF6","PAN_PVP_LiBF4","PVDF_PMMA_LiClO4","PEO_PVDF_LiBF4",

"PEO_LiTFSI_EC","PEO_LiTFSI_PC","PEO_LiPF6_EC","PEO_LiPF6_PC","PEO_LiClO4_EC",
"PAN_LiClO4_PC","PAN_LiPF6_EC","PMMA_LiClO4_PC","PMMA_LiPF6_EC","PVDF_LiTFSI_EC",
"PVDF_LiPF6_PC","PVP_LiClO4_EC","PVP_LiPF6_PC","PAN_LiTFSI_PC","PMMA_LiTFSI_EC",

"PEO_Gel_LiTFSI","PEO_Gel_LiPF6","PEO_Gel_LiClO4","PAN_Gel_LiTFSI","PAN_Gel_LiPF6",
"PMMA_Gel_LiClO4","PMMA_Gel_LiTFSI","PVDF_Gel_LiPF6","PVDF_Gel_LiClO4","PVP_Gel_LiTFSI",
"PEO_Gel_LiBF4","PAN_Gel_LiBF4","PMMA_Gel_LiBF4","PVDF_Gel_LiBF4","PVP_Gel_LiBF4",

"PEO_LiTFSI_Al2O3","PEO_LiPF6_SiO2","PEO_LiClO4_TiO2","PAN_LiTFSI_ZnO","PAN_LiPF6_Al2O3",
"PMMA_LiClO4_SiO2","PMMA_LiTFSI_TiO2","PVDF_LiPF6_ZnO","PVDF_LiClO4_Al2O3","PVP_LiTFSI_SiO2",
"PEO_LiBF4_TiO2","PAN_LiBF4_ZnO","PMMA_LiBF4_Al2O3","PVDF_LiBF4_SiO2","PVP_LiBF4_TiO2",

"Crosslinked_PEO_LiTFSI","Crosslinked_PEO_LiPF6","BlockCopolymer_PEO_LiClO4",
"StarPolymer_PEO_LiBF4","Hyperbranched_PEO_LiTFSI",
"IonicLiquid_PEO_LiTFSI","IonicLiquid_PAN_LiPF6","IonicLiquid_PMMA_LiClO4",
"IonicLiquid_PVDF_LiTFSI","IonicLiquid_PVP_LiPF6",
"CeramicHybrid_PEO_LiTFSI","CeramicHybrid_PAN_LiPF6","CeramicHybrid_PMMA_LiClO4",
"CeramicHybrid_PVDF_LiBF4","CeramicHybrid_PVP_LiTFSI"
]

df = pd.DataFrame({"Sample": samples})

# Extract features
df["Polymer"] = df["Sample"].apply(lambda x: x.split("_")[0])
df["Salt_Type"] = df["Sample"].apply(lambda x: [i for i in x.split("_") if "Li" in i][0])

print(df.head())




#2nd code
import numpy as np

np.random.seed(42)

df["Chain_Length"] = np.random.randint(100, 1000, len(df))
df["Glass_Transition_Temperature"] = np.random.uniform(180, 350, len(df))
df["Temperature"] = np.random.uniform(250, 350, len(df))
df["Backbone_Flexibility"] = np.random.uniform(0, 1, len(df))
df["Dielectric_Constant"] = np.random.uniform(2, 20, len(df))
df["Ion_Diffusivity"] = np.random.uniform(1e-12, 1e-9, len(df))
df["Heat_Capacity"] = np.random.uniform(1.0, 3.0, len(df))

print(df.head())

#3rd code
# Ionic conductivity (based on physical relations)
df["Ionic_Conductivity"] = (
    1e-6 * df["Backbone_Flexibility"] +
    0.01 * df["Dielectric_Constant"]/20 +
    df["Ion_Diffusivity"]*1e6 +
    np.random.normal(0, 1e-5, len(df))
)

# Resistivity = inverse of conductivity
df["Resistivity"] = 1 / df["Ionic_Conductivity"]

print(df.head())

#4th code

# Introduce missing values
for col in df.columns[2:]:
    df.loc[df.sample(frac=0.1).index, col] = np.nan

# Fill missing values
df.fillna(df.mean(numeric_only=True), inplace=True)

# Save dataset
df.to_excel("polymer_electrolyte_dataset.xlsx", index=False)

print("Dataset saved successfully!")



#width code

df.to_excel("file.xlsx", index=False)

from openpyxl import load_workbook

wb = load_workbook("file.xlsx")
ws = wb.active

for col in ws.columns:
    max_length = 0
    col_letter = col[0].column_letter
    for cell in col:
        if cell.value:
            max_length = max(max_length, len(str(cell.value)))
    ws.column_dimensions[col_letter].width = max_length + 2

wb.save("file.xlsx")
