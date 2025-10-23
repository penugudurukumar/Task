import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt

tips = sns.load_dataset("tips")


avg_bill = tips.groupby(["day", "time"])["total_bill"].mean().reset_index()


max_tip = tips.groupby("smoker")["tip"].max().reset_index()


print("Average Total Bill by Day and Time:")
print(avg_bill)
print("\nMaximum Tip by Smoker Status:")
print(max_tip)

plt.figure(figsize=(8,5))
sns.barplot(data=avg_bill, x="day", y="total_bill", hue="time")
plt.title("Average Total Bill by Day and Time")
plt.ylabel("Average Total Bill ($)")
plt.xlabel("Day")
plt.show()

plt.figure(figsize=(6,4))
sns.barplot(data=max_tip, x="smoker", y="tip", palette="coolwarm")
plt.title("Maximum Tip by Smoker Status")
plt.ylabel("Maximum Tip ($)")
plt.xlabel("Smoker")
plt.show()
