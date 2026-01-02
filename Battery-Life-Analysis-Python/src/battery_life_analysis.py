# Battery Life & Capacity Degradation Analysis
# Author: Ashrafujjaman Raky

import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
data = pd.read_csv('/Users/ashrafujjamanraky/Desktop/Battery-Life-Analysis-Python/data/battery_cycle_data.csv')

cycle = data['cycle']
capacity = data['capacity_Ah']

# Compute degradation metrics
initial_capacity = capacity.iloc[0]
current_capacity = capacity.iloc[-1]

capacity_loss = initial_capacity - current_capacity
capacity_retention = (current_capacity / initial_capacity) * 100

degradation_rate = capacity_loss / (cycle.iloc[-1])   # Ah per cycle

# Determine End-of-Life (80% capacity rule)
eol_capacity = 0.8 * initial_capacity
eol_cycle = next(iter(data[capacity <= eol_capacity]['cycle']), None)

if eol_cycle is None:
    print("No cycle meets the EOL capacity condition")

print("Initial Capacity (Ah):", initial_capacity)
print("Current Capacity (Ah):", current_capacity)
print("Capacity Retention (%):", round(capacity_retention, 2))
print("Total Capacity Loss (Ah):", round(capacity_loss, 3))
print("Degradation Rate (Ah per cycle):", round(degradation_rate, 5))
print("Estimated End-of-Life Cycle:", eol_cycle)

# --------- Plots ---------

# Capacity vs Cycle
plt.figure()
plt.plot(cycle, capacity, linewidth=2)
plt.xlabel("Cycle Number")
plt.ylabel("Capacity (Ah)")
plt.title("Battery Capacity vs Cycle Life")
plt.grid(True)
plt.savefig("/Users/ashrafujjamanraky/Desktop/Battery-Life-Analysis-Python/results/capacity_trend.png")

# Degradation Trend (percent loss)
deg_percent = (1 - (capacity / initial_capacity)) * 100

plt.figure()
plt.plot(cycle, deg_percent, linewidth=2)
plt.xlabel("Cycle Number")
plt.ylabel("Capacity Loss (%)")
plt.title("Battery Degradation Trend")
plt.grid(True)
plt.savefig("/Users/ashrafujjamanraky/Desktop/Battery-Life-Analysis-Python/results/degradation_rate.png")
