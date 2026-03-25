# Storytelling with Graphs

import matplotlib.pyplot as plt

# Sample data
subjects = ["Math", "Science", "English", "History"]
marks = [85, 90, 78, 88]

# Bar Chart
plt.bar(subjects, marks)
plt.title("Student Marks - Bar Chart")
plt.xlabel("Subjects")
plt.ylabel("Marks")
plt.show()

# Pie Chart
plt.pie(marks, labels=subjects, autopct="%1.1f%%")
plt.title("Marks Distribution - Pie Chart")
plt.show()

# Histogram
plt.hist(marks)
plt.title("Marks Distribution - Histogram")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()