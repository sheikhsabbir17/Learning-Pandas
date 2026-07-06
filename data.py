import pandas as pd

df = pd.read_csv('data.csv')
#print("Display First 5 rows of data set:")
#print(df.head())
#print("Display First 10 rows of data set:")
#print(df.head(10))
#print("Display last 10 rows of data set:")
#print(df.tail(10))

print("Display information about the data sets:")
print(df.info())
print("Descriptive Statistics")
print(df.describe())