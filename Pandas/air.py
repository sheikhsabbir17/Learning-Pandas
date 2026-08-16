from matplotlib.axes import Axes
import pandas as pd
import matplotlib.pyplot as plt

air_quality = pd.read_csv("air_quality_no2.csv")
#print(air_quality.head(10))
#air_quality.plot()
# I wnt to plot only the columns of the data table with the data from Paris.

#air_quality["station_paris"].plot()

#I want to visually compare the 𝑁⁢𝑂2 values measured in London versus Paris.
#air_quality.plot.scatter(x="station_london", y="station_paris")

#I want each of the columns in a separate subplot.
#axs = air_quality.plot.area(figsize=(12,4), subplots=True)

#plt.show()

#How to create new columns derived from existing columns

#I want to express the 𝑁⁢𝑂2 concentration of the station in London in mg/m3.

air_quality["station_london_mg_m3"] = air_quality["station_london"] * 1.882
#print(air_quality.head())

#I want to check the ratio of the values in Paris versus Antwerp and save the result in a new column.

air_quality["paris_antwerp_ratio"] = (air_quality["station_paris"] / air_quality["station_antwerp"])
print(air_quality.head())

