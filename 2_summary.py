# Import pandas to work with the CSV file.
import pandas as pd

# Read the third-class passenger data.
third_class = pd.read_csv("third_class.csv")

# Calculate the mean survival value for each sex.
survival_by_sex = third_class.groupby("Sex").agg({"Survived": "mean"})

# Save the summary data.
survival_by_sex.to_csv("survival.csv")
