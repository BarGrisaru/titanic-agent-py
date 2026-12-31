# Import pandas to work with the CSV file.
import pandas as pd

# Import pyplot to save the graph.
import matplotlib.pyplot as plt

# Read the survival summary data.
survival = pd.read_csv("survival.csv")

# Create a bar graph of mean survival by sex.
survival.plot(x="Sex", y="Survived", kind="bar")

# Save the graph as an image.
plt.savefig("survival.png")
