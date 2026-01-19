import sqlite3
import pandas
import matplotlib.pyplot as plt

connection = sqlite3.connect('sensorDB')

# 3. Load data into a Pandas DataFrame
query = "SELECT Timestamp, Temperature, Humidity, Pressure FROM sensordata"
df = pandas.read_sql_query(query, connection)
connection.close()

df['Timestamp'] = pandas.to_datetime(df['Timestamp'])

fig, ax1 = plt.subplots(figsize=(12, 7))


ax1.set_xlabel('Time')
ax1.set_ylabel('Temperature (°C) / Humidity (%)', color='black')

ax1.scatter(df['Timestamp'], df['Temperature'], color='red', label='Temperature (*C)', s=15)
ax1.scatter(df['Timestamp'], df['Humidity'], color='blue', label='Humidity (%)', s=15)
ax1.tick_params(axis='y')

ax2 = ax1.twinx()  
ax2.set_ylabel('Pressure (hPa)', color='black')

ax2.scatter(df['Timestamp'], df['Pressure'], color='green', label='Pressure (hPa)', s=15)
ax2.tick_params(axis='y')
ax2.yaxis.set_major_formatter(plt.ScalarFormatter(useOffset=False))
ax2.ticklabel_format(style='plain', axis='y')

plt.title('SensorDB plot')
fig.tight_layout() 

lines1, labels1 = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(lines1 + lines2, labels1 + labels2, loc='upper left')

plt.grid(True, alpha=0.3)
print("Displaying scatter plot...")
plt.show()
