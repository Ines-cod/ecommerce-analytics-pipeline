import matplotlib.pyplot as plt

categories = [
    "cat_024",
    "cat_021",
    "cat_010",
    "cat_015",
    "cat_017",
    "cat_018",
    "cat_005",
    "cat_014",
    "cat_019",
    "cat_004"
]

revenue = [
    5347184.46,
    5220041.74,
    4862169.72,
    4673005.99,
    4538397.04,
    4412747.68,
    4377791.69,
    4372581.40,
    4304902.13,
    4255388.68
]

plt.figure(figsize=(10,6))
plt.bar(categories, revenue)
plt.title("Top Revenue Categories")
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("Top_Revenue_Categories.png")
plt.show()