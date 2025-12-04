import matplotlib.pyplot as plt

# Simple population age data
ages = [12, 25, 30, 22, 40, 55, 60, 35, 28, 18, 20, 42, 50, 33, 45]

plt.hist(ages, bins=5, edgecolor='black')
plt.title("Population Age Distribution")
plt.xlabel("Age")
plt.ylabel("Frequency")
plt.show()