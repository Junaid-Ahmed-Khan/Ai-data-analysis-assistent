import difflib
import numpy as np
import re

class QuestionAnswer:

    def __init__(self, dataframe):

        self.df = dataframe

        self.numeric_columns = list(
            self.df.select_dtypes(include=np.number).columns
        )

        self.categorical_columns = list(
            self.df.select_dtypes(exclude=np.number).columns
        )

        self.stop_words = {
            "what", "is", "the", "of", "for", "in",
            "average", "mean",
            "maximum", "highest", "largest", "max",
            "minimum", "lowest", "smallest", "min",
            "total", "sum",
            "median",
            "standard", "deviation", "std",
            "count", "how", "many",
            "most", "common", "frequent",
            "mode"
        }

    # -----------------------------------------
    # Find Column
    # -----------------------------------------


    def find_column(self, question):

        question = question.lower()

        # Split into individual words
        words = re.findall(r"\b[\w\.]+\b", question)

        columns = [col.lower() for col in self.df.columns]

        # -------- Exact whole-word match --------

        for word in words:
            if word in columns:
                return self.df.columns[columns.index(word)]

        # -------- Fuzzy match --------

        stop_words = {
            "what","is","the","of","for","in",
            "average","mean",
            "maximum","highest","largest","max",
            "minimum","lowest","smallest","min",
            "total","sum",
            "median",
            "count","how","many",
            "mode","most","common","frequent",
            "standard","deviation","std"
        }

        meaningful_words = [
            w for w in words
            if w not in stop_words
        ]

        for word in meaningful_words:

            match = difflib.get_close_matches(
                word,
                columns,
                n=1,
                cutoff=0.8
            )

            if match:
                return self.df.columns[
                    columns.index(match[0])
                ]

        return None

    # -----------------------------------------
    # Answer Question
    # -----------------------------------------

    def answer_question(self, question):

        question = question.lower()

        words = question.split()

        column = self.find_column(question)

        print("Question :", question)
        print("Matched Column :", column)

        if column is None:

            return "Sorry, I couldn't identify the requested column."

        # ---------- Average ----------

        if "average" in words or "mean" in words:

            if column in self.numeric_columns:

                return round(
                    self.df[column].mean(),
                    2
                )

            return f"{column} is not numeric."

        # ---------- Maximum ----------

        if any(
            word in words
            for word in [
                "maximum",
                "highest",
                "largest",
                "max"
            ]
        ):

            return self.df[column].max()

        # ---------- Minimum ----------

        if any(
            word in words
            for word in [
                "minimum",
                "lowest",
                "smallest",
                "min"
            ]
        ):

            return self.df[column].min()

        # ---------- Sum ----------

        if "total" in words or "sum" in words:

            if column in self.numeric_columns:

                return round(
                    self.df[column].sum(),
                    2
                )

            return f"{column} is not numeric."

        # ---------- Median ----------

        if "median" in words:

            if column in self.numeric_columns:

                return round(
                    self.df[column].median(),
                    2
                )

            return f"{column} is not numeric."

        # ---------- Standard Deviation ----------

        if (
            "std" in words or
            (
                "standard" in words and
                "deviation" in words
            )
        ):

            if column in self.numeric_columns:

                return round(
                    self.df[column].std(),
                    2
                )

            return f"{column} is not numeric."

        # ---------- Mode ----------

        if (
            "mode" in words or
            (
                "most" in words and
                (
                    "common" in words or
                    "frequent" in words
                )
            )
        ):

            return self.df[column].mode().iloc[0]

        # ---------- Count ----------

        if (
            "count" in words or
            (
                "how" in words and
                "many" in words
            )
        ):

            return int(
                self.df[column].count()
            )

        return "Sorry, I couldn't understand the question."