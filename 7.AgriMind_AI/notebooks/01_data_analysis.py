
import pandas as pd

# Load the agricultural dataset
df = pd.read_csv("C:\\Users\\Gopi Reddy\\NIT7PM\\New_project\\7.AgriMind_AI\\datasets\\raw\\crop_recommendation.csv")

# Display first 5 rows
print("FIRST FIVE ROWS:")
print(df.head())

# Display dataset dimensions
print("\nDATASET SHAPE:")
print(df.shape)

# Display column names
print("\nCOLUMN NAMES:")
print(df.columns)

# Display dataset information
print("\nDATASET INFORMATION:")
print(df.info())

# Display statistical summary
print("\nSTATISTICAL SUMMARY:")
print(df.describe())


# Check missing values
print("\nMISSING VALUES:")
print(df.isnull().sum())

# Check duplicate records
print("\nDUPLICATE RECORDS:")
print(df.duplicated().sum())

# Check total number of records
print("\nTOTAL RECORDS:")
print(len(df))


import matplotlib.pyplot as plt
import seaborn as sns

# Count records for each crop
crop_counts = df["label"].value_counts()

print("\nCROP DISTRIBUTION:")
print(crop_counts)

# Create bar chart
plt.figure(figsize=(12, 6))

sns.countplot(
    data=df,
    x="label",
    order=df["label"].value_counts().index
)

plt.title("Crop Distribution in AgriMind AI")
plt.xlabel("Crop Name")
plt.ylabel("Number of Records")
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()


# Average soil nutrients for each crop

nutrient_analysis = df.groupby("label")[["N", "P", "K"]].mean()

print("\nAVERAGE NPK VALUES FOR EACH CROP:")
print(nutrient_analysis)


# NPK Heatmap

plt.figure(figsize=(10, 8))

sns.heatmap(
    nutrient_analysis,
    annot=True,
    fmt=".1f",
    cmap="YlGnBu"
)

plt.title("Average NPK Values for Different Crops")
plt.xlabel("Soil Nutrients")
plt.ylabel("Crop Name")

plt.tight_layout()
plt.show()


# Average weather conditions for each crop

weather_analysis = df.groupby("label")[
    ["temperature", "humidity", "rainfall"]
].mean()

print("\nAVERAGE WEATHER CONDITIONS:")
print(weather_analysis)

# Visualize weather conditions
weather_analysis.plot(
    kind="bar",
    figsize=(14, 6)
)

plt.title("Average Weather Conditions by Crop")
plt.xlabel("Crop Name")
plt.ylabel("Average Values")
plt.xticks(rotation=45)
plt.legend(title="Parameters")
plt.tight_layout()
plt.show()
