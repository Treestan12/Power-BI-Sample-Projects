import pandas as pd
import numpy as np

df = pd.read_csv(r"C:\Users\trist\Datasets\Industrial\equipment_anomaly_data.csv")

params = ["temperature", "pressure", "vibration", "humidity"]

stats = df[params].agg(["mean", "std"])
print(stats)

z_scores = (df[params] - stats.loc["mean"]) / stats.loc["std"]
z_scores = z_scores.add_prefix("Z_")

df = pd.concat([df, z_scores], axis=1)

df["Anomaly_Cause"] = np.where(
    df["faulty"] == 1,
    z_scores.abs().idxmax(axis=1).str.replace("Z_", ""),
    np.nan
)

df.to_csv(
    r"C:\Users\trist\Datasets\Industrial\equipment_anomaly_enriched.csv",
    index=False
)
