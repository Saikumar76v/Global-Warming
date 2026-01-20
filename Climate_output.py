import pandas as pd
import matplotlib.pyplot as plt
import os
import numpy as np

# ==============================
# 1. Load Data
# ==============================
url = 'https://data.giss.nasa.gov/gistemp/tabledata_v4/GLB.Ts+dSST.csv'
data = pd.read_csv(url, skiprows=1)

# ==============================
# 2. Clean Data
# ==============================
# Replace "***" with NaN
data.replace('***', np.nan, inplace=True)

# Remove rows with missing 'J-D' values
data_clean = data.dropna(subset=['J-D'])

# Convert columns
data_clean['Year'] = data_clean['Year'].astype(int)
data_clean['J-D'] = data_clean['J-D'].astype(float)

# Keep only Year and Annual Anomaly
temperature_data = data_clean[['Year', 'J-D']]

# ==============================
# 3. Create output folder
# ==============================
output_folder = r"C:\Users\CHANDU\OneDrive\Desktop\global warming_output"
os.makedirs(output_folder, exist_ok=True)

# ==============================
# 4. Plot Temperature Trend
# ==============================
plt.style.use("seaborn-v0_8-darkgrid")
plt.figure(figsize=(10,5))

plt.plot(temperature_data['Year'], temperature_data['J-D'], color="#1f77b4", linewidth=2)
plt.title("Global Annual Temperature Anomaly (NASA GISS)", fontsize=16, fontweight="bold")
plt.xlabel("Year", fontsize=12)
plt.ylabel("Temperature Anomaly (°C)", fontsize=12)
plt.grid(True, linestyle="--", alpha=0.6)

# Save resume-friendly plot
fig_path = os.path.join(output_folder, "global_temp_trend.png")
plt.savefig(fig_path, dpi=300, bbox_inches="tight")
plt.show()

print(f"📊 Plot saved at: {fig_path}")
