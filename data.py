import pandas as pd

df = pd.read_csv('data.csv')
#print("Display First 5 rows of data set:")
#print(df.head())
#print("Display First 10 rows of data set:")
#print(df.head(10))
#print("Display last 10 rows of data set:")
#print(df.tail(10))

#print("Display information about the data sets:")
#print(df.info())
#print("Descriptive Statistics")
#print(df.describe())

# How do I select specific columns from a DataFrame?

calories = df["Calories"]

#print(calories.head(10))  #it returns pandas series

pulse_calories = df[["Pulse","Calories"]]
#print(pulse_calories.head(8))  # it will returns pandas DataFrame
#print(type(pulse_calories))

# How do i select specific rows from a DataFrame?

maxCalories_400 = df[df["Calories"] > 400]
print(maxCalories_400.head(10))
print(type(maxCalories_400))