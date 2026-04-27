# Hourly CPU load data, you can randomly generate one.
import matplotlib.pyplot as plt

cpu_usage = [32, 45, 50, 38, 60, 72, 55, 68]
hours = [1, 2, 3, 4, 5, 6, 7, 8]

plt.plot(hours, cpu_usage, marker='o')

plt.title("CPU Usage Over 8-Hour Shift")
plt.xlabel("Hour")
plt.ylabel("CPU Usage (%)")

plt.grid(True)

plt.savefig("system_usage_line.png")
plt.show()