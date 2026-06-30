import matplotlib.pyplot as plt

segments = [
    "High Value",
    "Medium Value",
    "Low Value"
]

counts = [
    2664,
    2310,
    26
]

plt.figure(figsize=(7,5))
plt.pie(counts, labels=segments, autopct="%1.1f%%")

plt.title("Customer Segmentation")

plt.savefig("Customer_Segments.png")
plt.show()