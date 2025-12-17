import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv("Bestsellers with categories.csv")
df.head(10)
df.info()

df.isnull().sum()

var_UserRating = np.var(df["User Rating"])
print(f"Variance of User rating is:{var_UserRating}")

std_UserRating = np.std(df["User Rating"])
print(f"Standard deviation of User rating is:{std_UserRating}")

var_Price = np.var(df["Price"])
print(f"Variance of Price is:{var_Price}")

std_Price = np.std(df["Price"])
print(f"Standard deviation of Price is:{std_Price}")

plt.hist(df["User Rating"], bins=10)
plt.xlabel("User Rating")
plt.ylabel("Frequency")
plt.title("Distribution of User Ratings")
plt.show()

plt.hist(df["Price"], bins=10)
plt.xlabel("Price")
plt.ylabel("Frequency")
plt.title("Distribution of Price")
plt.show()