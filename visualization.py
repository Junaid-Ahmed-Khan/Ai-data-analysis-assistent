import os
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

class Visualizer:
    def __init__(self, dataframe):
        self.df = dataframe
        self.numeric_columns = list(
            self.df.select_dtypes(include=np.number).columns
        )
        self.categorical_columns = list(
            self.df.select_dtypes(
                exclude=np.number
            ).columns
        )
        os.makedirs("charts", exist_ok=True)

    # Automatic Visualization
    def visualize(self):
        if self.categorical_columns and self.numeric_columns:
            return self.bar_chart()
        elif len(self.numeric_columns) >= 2:
            return self.scatter_plot()
        elif len(self.numeric_columns) == 1:
            return self.histogram()
        else:
            raise Exception("No suitable columns found for visualization.")
        
    # Bar Chart
    def bar_chart(self):
        category = self.categorical_columns[0]
        value = self.numeric_columns[0]
        chart = (
            self.df.groupby(category)[value]
            .mean()
            .sort_values(ascending=False)
            .round(2)
        )
        plt.figure(figsize=(8, 5))
        sns.barplot(
            x=chart.index,
            y=chart.values
        )
        plt.title(f"Average {value} by {category}")
        plt.xlabel(category)
        plt.ylabel(f"Average {value}")
        plt.xticks(rotation=20)
        path = os.path.join(
            "charts",
            "bar_chart.png"
        )
        plt.tight_layout()
        plt.savefig(path)
        plt.close()
        return {
            "chart_type": "Bar Chart",
            "title": f"Average {value} by {category}",
            "x_axis": category,
            "y_axis": f"Average {value}",
            "chart_path": path,
            "values": chart.to_dict(),
            "summary": {
                "highest_category": chart.idxmax(),
                "highest_value": float(chart.max()),
                "lowest_category": chart.idxmin(),
                "lowest_value": float(chart.min())
            }
        }
    # Histogram
    def histogram(self):
        column = self.numeric_columns[0]
        plt.figure(figsize=(8, 5))
        sns.histplot(
            self.df[column],
            kde=True
        )
        plt.title(f"Distribution of {column}")
        plt.xlabel(column)
        plt.ylabel("Frequency")
        path = os.path.join(
            "charts",
            "histogram.png"
        )
        plt.tight_layout()
        plt.savefig(path)
        plt.close()
        return {
            "chart_type": "Histogram",
            "title": f"Distribution of {column}",
            "x_axis": column,
            "y_axis": "Frequency",
            "chart_path": path,
            "summary": {
                "mean": round(
                    self.df[column].mean(),
                    2
                ),
                "median": round(
                    self.df[column].median(),
                    2
                ),
                "maximum": float(
                    self.df[column].max()
                ),
                "minimum": float(
                    self.df[column].min()
                )
            }
        }
    # Scatter Plot
    def scatter_plot(self):
        x = self.numeric_columns[0]
        y = self.numeric_columns[1]
        plt.figure(figsize=(8, 5))
        sns.scatterplot(
            data=self.df,
            x=x,
            y=y
        )
        plt.title(f"{y} vs {x}")
        path = os.path.join(
            "charts",
            "scatter.png"
        )
        plt.tight_layout()
        plt.savefig(path)
        plt.close()
        return {
            "chart_type": "Scatter Plot",
            "title": f"{y} vs {x}",
            "x_axis": x,
            "y_axis": y,
            "chart_path": path,
            "summary": {
                "correlation": round(
                    self.df[[x, y]]
                    .corr()
                    .iloc[0, 1],

                    2
                )
            }
        }