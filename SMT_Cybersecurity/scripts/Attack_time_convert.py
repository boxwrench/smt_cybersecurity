from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
input_file = PROJECT_ROOT / "data" / "raw" / "List_of_attacks_Final.csv"
output_file = PROJECT_ROOT / "data" / "processed" / "List_of_attacks_Final_fixed.csv"

df = pd.read_csv(input_file)
df.columns = df.columns.str.strip()

df["Start Time"] = pd.to_datetime(
    df["Start Time"], format="%d/%m/%Y %H:%M:%S", errors="coerce"
)

end_time_fixed = []
for _, row in df.iterrows():
    start_time = row["Start Time"]
    raw_end_time = str(row["End Time"]).strip()

    try:
        if "/" in raw_end_time:
            end_dt = pd.to_datetime(
                raw_end_time, format="%d/%m/%Y %H:%M:%S", errors="coerce"
            )
        else:
            end_str = start_time.strftime("%d/%m/%Y") + " " + raw_end_time
            end_dt = pd.to_datetime(
                end_str, format="%d/%m/%Y %H:%M:%S", errors="coerce"
            )
    except Exception:
        end_dt = pd.NaT

    end_time_fixed.append(end_dt)

df["End Time"] = pd.to_datetime(end_time_fixed)
df["Start Time"] = df["Start Time"].dt.strftime("%m/%d/%Y %I:%M:%S %p")
df["End Time"] = df["End Time"].dt.strftime("%m/%d/%Y %I:%M:%S %p")

df.to_csv(output_file, index=False)
print("Start/end time conversion complete:", output_file)
