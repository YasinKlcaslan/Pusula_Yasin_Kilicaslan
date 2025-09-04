import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from ydata_profiling import ProfileReport

def run_eda(file_path: str, report_file: str = "EDA_Report.html"):

    # Load data
    df = pd.read_excel(file_path)

    # Basic info
    print("Dataset shape:", df.shape)
    print("\nFirst 5 rows:")
    print(df.head())
    print("\nMissing values per column:\n", df.isnull().sum())

    # Summary statistics
    print("\nSummary statistics for numerical columns:")
    print(df.describe().T)

    # Target variable distribution
    if "TedaviSuresi" in df.columns:
        plt.figure(figsize=(8, 5))
        sns.histplot(df["TedaviSuresi"], bins=30, kde=True)
        plt.title("Distribution of Treatment Duration")
        plt.xlabel("Sessions")
        plt.ylabel("Frequency")
        plt.show()

    # Example categorical distribution
    if "Cinsiyet" in df.columns:
        plt.figure(figsize=(6, 4))
        sns.countplot(x="Cinsiyet", data=df)
        plt.title("Gender Distribution")
        plt.show()

    # Correlation matrix
    plt.figure(figsize=(10, 6))
    sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm")
    plt.title("Correlation Matrix")
    plt.show()

    # Automated profiling report
    profile = ProfileReport(df, title="EDA Report", explorative=True)
    profile.to_file(report_file)
    print(f"Automated EDA report saved as: {report_file}")

    return df

if __name__ == "__main__":
    file_path = "Talent_Academy_Case_DT_2025.xlsx"
    run_eda(file_path)