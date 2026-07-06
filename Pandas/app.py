import pandas as pd

data = {
    "Name": ['Ram', 'Shyam', 'Mukesh'],
    "Age": [15,27,33],
    "City": ['Mumbai', 'Delhi', 'Patna']
}

df = pd.DataFrame(data)
print(df)

#df.to_csv("output.csv", index=False)
#df.to_json("output.json", index=False)
df.to_excel("output.xlsx", index=False)