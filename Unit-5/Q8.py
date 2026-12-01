# Q8. Plot line, bar, histogram and pie charts using Python
# Install: pip install matplotlib

import matplotlib.pyplot as plt

# 1. Line chart
months = ["Jan", "Feb", "Mar", "Apr"]
sales = [100, 150, 120, 180]
plt.figure()
plt.plot(months, sales, marker="o")
plt.title("Monthly Sales - Line Chart")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.grid(True)
plt.show()

# 2. Bar chart
subjects = ["Python", "DBMS", "AI", "OS"]
marks = [85, 78, 92, 80]
plt.figure()
plt.bar(subjects, marks)
plt.title("Subject Marks - Bar Chart")
plt.xlabel("Subject")
plt.ylabel("Marks")
plt.show()

# 3. Histogram
ages = [18, 19, 19, 20, 20, 20, 21, 22, 22, 23, 24]
plt.figure()
plt.hist(ages, bins=5, edgecolor="black")
plt.title("Age Distribution - Histogram")
plt.xlabel("Age")
plt.ylabel("Frequency")
plt.show()

# 4. Pie chart
labels = ["Python", "DBMS", "AI", "OS"]
study_hours = [4, 3, 2, 1]
plt.figure()
plt.pie(study_hours, labels=labels, autopct="%1.1f%%")
plt.title("Study Time - Pie Chart")
plt.show()
