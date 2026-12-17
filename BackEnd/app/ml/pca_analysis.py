
from pathlib import Path

import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

# 1. Load dataset
project_root = Path(__file__).resolve().parents[2]
file_path = project_root / "dataset" / "laboratory_data.csv"

df = pd.read_csv(file_path)

# 2. Select numerical features
features = [
    "age",
    "hemoglobin",
    "wbc",
    "platelets",
    "glucose",
    "creatinine"
]

X = df[features]

# 3. Handle missing values for this PCA exercise
X = X.fillna(X.median())

# 4. Standardize features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# 5. Apply PCA
pca = PCA(n_components=2)

X_pca = pca.fit_transform(X_scaled)

# 6. Display results
print("Original feature count:", X.shape[1])
print("Reduced feature count:", X_pca.shape[1])

print("\nExplained variance ratio:")
print(pca.explained_variance_ratio_)

print(
    "\nTotal variance retained:",
    pca.explained_variance_ratio_.sum()
)

# 7. Create PCA output DataFrame
pca_df = pd.DataFrame(
    X_pca,
    columns=["PC1", "PC2"]
)

print("\nPCA output:")
print(pca_df.head())




# Find the number of components needed to retain 90% variance

pca_full = PCA()

X_pca_full = pca_full.fit_transform(X_scaled)

cumulative_variance = pca_full.explained_variance_ratio_.cumsum()

print("\nExplained variance by each component:")
print(pca_full.explained_variance_ratio_)

print("\nCumulative explained variance:")
print(cumulative_variance)

# Find components required for 90% variance
required_components = (
    (cumulative_variance >= 0.90).argmax() + 1
)

print(
    "\nComponents required for 90% variance:",
    required_components
)
