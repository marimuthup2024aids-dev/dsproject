import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
from matplotlib.patches import Patch



import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("accident.csv")

# Data cleaning
df = df.dropna(subset=["Age", "Gender", "Speed_of_Impact", "Helmet_Used", "Seatbelt_Used", "Survived"])
df["Speed_of_Impact"] = pd.to_numeric(df["Speed_of_Impact"], errors="coerce")
df["Age"] = pd.to_numeric(df["Age"], errors="coerce")
df = df.dropna(subset=["Speed_of_Impact", "Age"])

# Summary statistics
print("Total records:", len(df))
print("\nMissing values per column:")
print(df.isnull().sum())
print("\nDuplicate rows:", df.duplicated().sum())
print("\nDescriptive statistics:")
print(df.describe())

# Survival rate by age
plt.figure(figsize=(10,6))
sns.histplot(data=df, x="Age", hue="Survived", multiple="stack", bins=20)
plt.title("Survival by Age")
plt.xlabel("Age")
plt.ylabel("Count")
plt.tight_layout()
plt.show()

# Survival rate by gender
plt.figure(figsize=(7,5))
sns.countplot(data=df, x="Gender", hue="Survived")
plt.title("Survival by Gender")
plt.xlabel("Gender")
plt.ylabel("Count")
plt.tight_layout()
plt.show()

# Survival rate by helmet use
plt.figure(figsize=(7,5))
sns.countplot(data=df, x="Helmet_Used", hue="Survived")
plt.title("Survival by Helmet Use")
plt.xlabel("Helmet Used")
plt.ylabel("Count")
plt.tight_layout()
plt.show()

# Survival rate by seatbelt use
plt.figure(figsize=(7,5))
sns.countplot(data=df, x="Seatbelt_Used", hue="Survived")
plt.title("Survival by Seatbelt Use")
plt.xlabel("Seatbelt Used")
plt.ylabel("Count")
plt.tight_layout()
plt.show()

# Survival rate by speed of impact
plt.figure(figsize=(10,6))
sns.histplot(data=df, x="Speed_of_Impact", hue="Survived", multiple="stack", bins=20)
plt.title("Survival by Speed of Impact")
plt.xlabel("Speed of Impact (km/h)")
plt.ylabel("Count")
plt.tight_layout()
plt.show()



# OBJECTIVE 2: Interaction of Weather and Light Conditions
'''

# --- Cleaning relevant columns ---
# Retaining rows with valid weather and light conditions
df_weather_light = df_cleaned[
    df_cleaned["WEATHERNAME"].notnull() & 
    df_cleaned["LGT_CONDNAME"].notnull()
]

# --- Create pivot table ---
pivot_table = df_cleaned.pivot_table(
    index="WEATHERNAME",
    columns="LGT_CONDNAME",
    values="FATALS",
    aggfunc="mean"  
)

# --- heatmap ---
plt.figure(figsize=(12, 7))
sns.heatmap(
    pivot_table,
    annot=True,
    fmt=".2f",
    cmap="YlOrRd",
    linewidths=0.5,
    linecolor='gray',
    cbar_kws={'label': 'Average Fatalities'}
)

plt.title("🔍 Average Fatalities by Weather and Lighting Conditions", fontsize=14, weight='bold')
plt.xlabel("Lighting Conditions")
plt.ylabel("Weather Conditions")
plt.xticks(rotation=30)
plt.tight_layout()
plt.show()
'''





# OBJECTIVE 4 : To quantify the impact of roadway function class and presence of work zones on the frequency and fatality count of crashes.
'''
plt.figure(figsize=(12, 6))
sns.boxplot(x="WRK_ZONENAME", y="FATALS", data=df_cleaned)
plt.title("Fatalities by Work Zone Presence")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
'''

#OBJECTIVE 5 : To determine whether the number of drunk drivers involved in a crash correlates with higher multi-fatality occurrences, using statistical thresholds.
'''
plt.figure(figsize=(10, 6))
sns.histplot(df_cleaned['VEH_PER_PERSON'], bins=30, kde=True)
plt.title("Vehicle-to-Person Ratio Distribution")
plt.xlabel("Vehicles / Persons")
plt.tight_layout()
plt.show()
'''

#OBJECTIVE 6: Junction Proximity vs Fatalities
'''
plt.figure(figsize=(12, 6))
sns.violinplot(x="RELJCT1NAME", y="FATALS", data=df_cleaned)
plt.title("Fatalities by Junction Relation")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
'''





