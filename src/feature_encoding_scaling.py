import pandas as pd
from sklearn.preprocessing import LabelEncoder, StandardScaler

# -----------------------------
# Load dataset
# -----------------------------
columns = [
    "age", "workclass", "fnlwgt", "education", "education_num",
    "marital_status", "occupation", "relationship", "race",
    "sex", "capital_gain", "capital_loss",
    "hours_per_week", "native_country", "income"
]

df = pd.read_csv(
    "../dataset/adult.csv",
    header=None,
    names=columns,
    na_values=" ?"
)

print("Dataset Shape:", df.shape)

# -----------------------------
# Handle missing values
# -----------------------------
df.dropna(inplace=True)

# -----------------------------
# Identify features
# -----------------------------
categorical_features = df.select_dtypes(include="object").columns
numerical_features = df.select_dtypes(include=["int64", "float64"]).columns

print("\nCategorical Features:")
print(categorical_features)

print("\nNumerical Features:")
print(numerical_features)

# -----------------------------
# Label Encoding (ordered)
# -----------------------------
label_encoder = LabelEncoder()

df["income"] = label_encoder.fit_transform(df["income"])

# -----------------------------
# One-Hot Encoding
# -----------------------------
df_encoded = pd.get_dummies(
    df,
    columns=[
        "workclass",
        "education",
        "marital_status",
        "occupation",
        "relationship",
        "race",
        "sex",
        "native_country"
    ],
    drop_first=True
)

# -----------------------------
# Feature Scaling
# -----------------------------
scaler = StandardScaler()

df_encoded[numerical_features] = scaler.fit_transform(
    df_encoded[numerical_features]
)

# -----------------------------
# Save processed dataset
# -----------------------------
df_encoded.to_csv("../outputs/adult_processed.csv", index=False)

print("\n✅ Feature encoding and scaling completed successfully.")
print("✅ Processed dataset saved in outputs/adult_processed.csv")
