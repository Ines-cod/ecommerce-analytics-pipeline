import matplotlib.pyplot as plt

stages = [
    "Sessions",
    "Product Views",
    "Cart Activity",
    "Purchases"
]

values = [
    100000,
    98755,
    65095,
    20591
]

plt.figure(figsize=(8,5))
plt.bar(stages, values)

plt.title("Customer Conversion Funnel")
plt.ylabel("Number of Sessions")

plt.tight_layout()

plt.savefig("Conversion_Funnel.png")
plt.show()