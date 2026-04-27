import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("server_log.csv.txt")

if "Timestamp" in df.columns:
    df = df.drop(columns=["Timestamp"])

df = df.fillna(df.mean(numeric_only=True))

service_means = df.mean(numeric_only=True)

plt.pie(service_means, labels=service_means.index, autopct='%1.1f%%')

plt.title("Average Server Response Time by Service")

plt.savefig("log_analysis_pie.png")

plt.show()