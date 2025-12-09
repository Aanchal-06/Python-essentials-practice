import matplotlib.pyplot as plt

# Sample data
x = [1, 2, 3, 4, 5]
y = [2, 5, 7, 1, 6]

# 1. Line Plot
plt.figure()
plt.plot(x, y)
plt.title("Line Plot")
plt.xlabel("X values")
plt.ylabel("Y values")
plt.show()

# 2. Scatter Plot
plt.figure()
plt.scatter(x, y)
plt.title("Scatter Plot")
plt.xlabel("X values")
plt.ylabel("Y values")
plt.show()

# 3. Bar Chart
plt.figure()
plt.bar(x, y)
plt.title("Bar Chart")
plt.xlabel("Categories")
plt.ylabel("Values")
plt.show()

# 4. Pie Chart
plt.figure()
data = [30, 20, 25, 15, 10]
labels = ["A", "B", "C", "D", "E"]
plt.pie(data, labels=labels, autopct="%1.1f%%")
plt.title("Pie Chart")
plt.show()

# 5. Box Plot
plt.figure()
plt.boxplot(y)
plt.title("Box Plot")
plt.ylabel("Values")
plt.show()
