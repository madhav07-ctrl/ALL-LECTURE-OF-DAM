"""
Lecture 12: Linear Regression and Principal Component Analysis (PCA)
Extracted from the uploaded Lectures 1-12 notebook.

Note: The source lecture includes correlation analysis and linear/multiple regression.
PCA is named in the lecture heading but no PCA implementation appears in the extracted cells.
Dataset expected by the original notebook: Starbucks_Stores_Data.xlsx (sheet: Stores).
"""

# # Lecture 12 Linear Regression , principle component analysis

import pandas as pd
import numpy as np

df = pd.read_excel("/content/Starbucks_Stores_Data.xlsx", sheet_name="Stores")

print("Rows:", df.shape[0], "| Columns:", df.shape[1])
df.head()


df. describe().round(1)

# # Which business variable do we want to relate and what type is each ?

numbers = df.select_dtypes(include="number").columns.tolist()
categories = df.select_dtypes(exclude="number").columns.tolist()

print("Number Variables:", len(numbers))
print("Category Variables:", len(categories))
print("Category Variables:", categories)

# The nine key variables we will use in Part C

key_cols = [
    "Social_Media_Spend_K",
    "App_Orders_Share_Pct",
    "Seats",
    "Staff_Count",
    "Avg_Wait_Time_Min",
    "Service_Score",
    "Repeat_Customer_Pct",
    "Monthly_Footfall_K",
    "Monthly_Sales_INR_Lakh"
]

# # Do stores with a high share of app orders sell more ?

import matplotlib.pyplot as plt


plt.scatter(
    df["App_Orders_Share_Pct"],
    df["Monthly_Sales_INR_Lakh"],
    alpha=0.6,
    color="#00704A"
)

plt.xlabel("Share of orders placed on the app (%)")
plt.ylabel("Monthly sales (INR lakh)")
plt.title("Stores with more app orders sell more")
plt.show()

# # Negative Relationship

# # Do longer waits mean fewer repeat customers ?

plt.scatter(
    df["Avg_Wait_Time_Min"],
    df["Repeat_Customer_Pct"],
    alpha=0.6,
    color="#C0392B"
)

plt.title("Longer waits, fewer repeat customers")
plt.xlabel("Average wait time (minutes)")
plt.ylabel("Repeat customers (%)")
plt.show()

# # Neutral Relationship - Does a bigger stone serve a better coffee ?

plt.scatter(
    df["Store_Area_SqFt"],
    df["Taste_Score"],
    alpha=0.6,
    color="grey"
)

plt.title("Store size and taste score")
plt.xlabel("Store area (sq ft)")
plt.ylabel("Taste score (1 to 10)")
plt.show()

# Coffecient and Correlation - How strong is the relationship among the variable and what is the function ?

r1 = df["App_Orders_Share_Pct"].corr(df["Monthly_Sales_INR_Lakh"])
r2 = df["Avg_Wait_Time_Min"].corr(df["Repeat_Customer_Pct"])
r3 = df["Store_Area_SqFt"].corr(df["Taste_Score"])

print("Ap share and sales    :", round(r1, 2))
print("Wat time and repeat   :", round(r2, 2))
print("Store area and taste   :", round(r3, 2))

# # Overall correlation matrix - How are all the key variables ralated to each other ?

corr = df[key_cols].corr().round(2)

corr

# # Heatmap - Where are the strong and weak realtionship ?

import seaborn as sns

sns.set_style("whitegrid")

plt.figure(figsize=(10, 7))
sns.heatmap(corr, annot=True, cmap="RdBu_r", vmin=-1, vmax=1)

plt.title("w the key store variables relate")
plt.show()

# # Statistical modelling - Linear regression and multiple regression

import statsmodels.formula.api as smf

m_social = smf.ols(
    "Monthly_Sales_INR_Lakh ~ Social_Media_Spend_K",
    data=df
).fit()

print(m_social.summary().tables[1])
print("R-squared:", round(m_social.rsquared, 2))


# # Interpretation of linear regression - A unit increase in social media spending is associated with 0.295 lakhs increase in monthly sales. R square social spending explains 45% of the variation in monthly sales P value/ significance level social media spending as a statiscially significant positive relationship with monthly sales

# # Negative Realtionship among variables in linear regression

m_wait = smf.ols(
    "Repeat_Customer_Pct ~ Avg_Wait_Time_Min",
    data=df
).fit()

print(m_wait.summary().tables[1])
print("R-squared:", round(m_wait.rsquared, 2))

# # Multiple linear regression - what are the other attributes that can affect montly sales ?

m_multi = smf.ols(
    "Monthly_Sales_INR_Lakh ~ Social_Media_Spend_K + App_Orders_Share_Pct",
    data=df
).fit()

print(m_multi.summary().tables[1])
print("R-squared:", round(m_multi.rsquared, 2))
