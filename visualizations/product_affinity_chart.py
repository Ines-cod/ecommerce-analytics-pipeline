import matplotlib.pyplot as plt

pairs = [
    "1323-1625",
    "0656-1281",
    "0837-1905",
    "0104-1831",
    "0904-1469"
]

counts = [4, 4, 4, 4, 4]

plt.figure(figsize=(8,5))
plt.bar(pairs, counts)

plt.title("Top Product Affinity Pairs")
plt.xlabel("Product Pair")
plt.ylabel("Times Purchased Together")

plt.tight_layout()

plt.savefig("Product_Affinity.png")
plt.show()