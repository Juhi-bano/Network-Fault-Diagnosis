import pandas as pd

# CSV file read karna
df = pd.read_csv("cases.csv")

# Dataset ki first 5 rows
print("First 5 rows:")
print(df.head())

# Dataset me kitni rows aur columns hain
print("\nDataset Shape:")
print(df.shape)

# Column names
print("\nColumns:")
print(df.columns)

# Har column ka data type
print("\nData Types:")
print(df.dtypes)


# Unique faults
print("\nExpected Faults:")
print(df["expected_fault"].value_counts())

# OSI Layer distribution
print("\nOSI Layer Distribution:")
print(df["osi_layer"].value_counts())

# Networking concepts
print("\nNetworking Concepts:")
print(df["concept_tag"].value_counts())

# Severity distribution
print("\nSeverity Distribution:")
print(df["severity"].value_counts())