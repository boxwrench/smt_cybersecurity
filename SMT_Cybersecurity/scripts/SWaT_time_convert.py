from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
input_file = PROJECT_ROOT / "data" / "raw" / "SWaT_Dataset_Attack_v0.csv"
output_file = (
    PROJECT_ROOT / "data" / "processed" / "SWaT_Dataset_Attack_v0_fixed_timestamp.csv"
)

df = pd.read_csv(input_file)
df.columns = df.columns.str.strip()
df["Timestamp"] = pd.to_datetime(df["Timestamp"], dayfirst=True, errors="coerce")
df["Timestamp"] = df["Timestamp"].dt.strftime("%m/%d/%Y %I:%M:%S %p")
df.to_csv(output_file, index=False)

print("Timestamp conversion complete:", output_file)
