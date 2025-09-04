import pandas as pd
import numpy as np
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
import joblib  

def build_preprocessing_pipeline(num_cols, cat_cols):
    
    # Numeric pipeline
    numeric_pipeline = Pipeline(steps=[
        ("imputer", SimpleImputer(strategy="mean")),
        ("scaler", StandardScaler())
    ])

    # Categorical pipeline
    categorical_pipeline = Pipeline(steps=[
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("encoder", OneHotEncoder(handle_unknown="ignore"))
    ])

    # Combine pipelines
    preprocessor = ColumnTransformer(transformers=[
        ("num", numeric_pipeline, num_cols),
        ("cat", categorical_pipeline, cat_cols)
    ])

    return preprocessor

def preprocess_and_save(file_path: str, output_excel: str = "Processed_Data.xlsx", output_csv: str = "Processed_Data.csv"):

    # Load dataset
    df = pd.read_excel(file_path)

    # Check target
    if "TedaviSuresi" not in df.columns:
        raise ValueError("Target column 'TedaviSuresi' not found in dataset.")

    y = df["TedaviSuresi"]
    X = df.drop(columns=["TedaviSuresi"])

    # Identify columns
    num_cols = X.select_dtypes(include=[np.number]).columns.tolist()
    cat_cols = X.select_dtypes(exclude=[np.number]).columns.tolist()

    print("Numerical features:", num_cols)
    print("Categorical features:", cat_cols)

    # Build pipeline
    preprocessor = build_preprocessing_pipeline(num_cols, cat_cols)

    # Fit + transform
    X_processed = preprocessor.fit_transform(X)

    # Get feature names
    ohe = preprocessor.named_transformers_["cat"].named_steps["encoder"]
    ohe_feature_names = ohe.get_feature_names_out(cat_cols)
    all_feature_names = num_cols + list(ohe_feature_names)

    # Create processed DataFrame
    processed_df = pd.DataFrame(
        X_processed.toarray() if hasattr(X_processed, "toarray") else X_processed,
        columns=all_feature_names
    )
    processed_df["TedaviSuresi"] = y.values

    # Save processed data
    processed_df.to_excel(output_excel, index=False)
    processed_df.to_csv(output_csv, index=False)

    print(f"Processed dataset saved as {output_excel} and {output_csv}")

    # Save pipeline for reuse
    joblib.dump(preprocessor, "preprocessing_pipeline.pkl")
    print("Preprocessing pipeline saved as preprocessing_pipeline.pkl")

    return processed_df

if __name__ == "__main__":
    file_path = "Talent_Academy_Case_DT_2025.xlsx"
    preprocess_and_save(file_path)