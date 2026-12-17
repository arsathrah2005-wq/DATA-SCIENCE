#time series analysis

import pandas as pd
import matplotlib.pyplot as plt

data=pd.read_csv("dataset/time_series_data.csv")
print(data.head())

#temperature

plt.plot(data["Timestamp"],data["Temperature (C)"],color="orange")
plt.show()

plt.plot(data["Timestamp"],data["Humidity (%)"],color="skyblue")
plt.show()

plt.plot(data["Timestamp"],data["Power Consumption (kWh)"],color="green")
plt.show()