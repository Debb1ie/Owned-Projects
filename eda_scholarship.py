import pandas as pd
import matplotlib.pyplot as plt

# Sample dataset
data = {
    "Region": ["NCR", "Region IV-A", "Region III", "NCR", "Region VII", "Region IV-A"],
    "Year": [2020, 2020, 2021, 2021, 2022, 2022],
    "Scholarships_Granted": [1200, 950, 700, 1400, 600, 1100],
    "Applicants": [3000, 2500, 1800, 3500, 1500, 2700]
}

df = pd.DataFrame(data)

# Acceptance rate
df["Acceptance_Rate"] = (df["Scholarships_Granted"] / df["Applicants"]) * 100

# Analysis
print("Average Acceptance Rate by Region:")
print(df.groupby("Region")["Acceptance_Rate"].mean())

# Visualization
plt.figure()
plt.bar(df["Region"], df["Acceptance_Rate"])
plt.xticks(rotation=30)
plt.title("Scholarship Acceptance Rate by Region")
plt.ylabel("Acceptance Rate (%)")
plt.tight_layout()
plt.show()
