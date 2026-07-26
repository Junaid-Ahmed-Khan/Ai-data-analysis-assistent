import pandas as pd
import numpy as np


class DataAnalyzer:

    def __init__(self):
        self.df = None

    # Load Dataset
    def load_dataset(self, file):
        try:
            self.df = pd.read_csv(file,index_col=0)
            return True
        except Exception as e:
            print(e)
            return False

    # Basic Dataset Information
    def dataset_info(self):
        info = {
            "rows": self.df.shape[0],
            "columns": self.df.shape[1],
            "column_names": list(self.df.columns),
            "missing_values": self.df.isna().sum().to_dict(),
            "data_types": self.df.dtypes.astype(str).to_dict(),
            "memory_usage_kb": round(
                self.df.memory_usage(deep=True).sum() / 1024,
                2
            )
        }
        return info

    # Dataset Preview
    def preview(self, rows=5):
        return self.df.head(rows)

    # Numeric Summary
    def numeric_summary(self):
        numeric = self.df.select_dtypes(include=np.number)
        if numeric.empty:
            return None
        return numeric.describe().round(2)
    
    # Categorical Summary
    def category_summary(self):
        categorical = self.df.select_dtypes(
            include=["object", "category"]
        )
        summary = {}
        for column in categorical.columns:
            summary[column] = categorical[column].value_counts().to_dict()
        return summary

    # Missing Value Report
    def missing_report(self):
        report = pd.DataFrame({
            "Missing Values": self.df.isna().sum(),
            "Percentage":
                (
                    self.df.isna().mean() * 100
                ).round(2)
        })
        return report

    # Numeric Columns
    def numeric_columns(self):
        return list(
            self.df.select_dtypes(
                include=np.number
            ).columns
        )
    # Categorical Columns
    def categorical_columns(self):
        return list(
            self.df.select_dtypes(
                exclude=np.number
            ).columns
        )
    # Correlation Matrix
    def correlation(self):
        numeric = self.df.select_dtypes(include=np.number)
        if numeric.empty:
            return None
        return numeric.corr().round(2)
    
    # Complete Analysis
    def analyze(self):
        return {

            "dataset_info": self.dataset_info(),
            "numeric_summary": self.numeric_summary(),
            "category_summary": self.category_summary(),
            "missing_report": self.missing_report(),
            "correlation": self.correlation()
        }