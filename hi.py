import pandas as pd
import matplotlib.pyplot as plt

# Load the CSV file
df = pd.read_csv("student_scores.csv")

# Add Total and Average columns (same as in Part B)
df['Total'] = df['Math'] + df['Science'] + df['English']
df['Average'] = df['Total'] / 3

# ---------- 1️⃣ Bar chart: Average marks in Math, Science, and English ----------
subjects = ['Math', 'Science', 'English']
avg_marks = [df['Math'].mean(), df['Science'].mean(), df['English'].mean()]

plt.figure(figsize=(7,5))
plt.bar(subjects, avg_marks, color=['skyblue','lightgreen','salmon'])
plt.title("Average Marks in Each Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.show()

# ---------- 2️⃣ Pie chart: Percentage of male and female students ----------
gender_count = df['Gender'].value_counts()

plt.figure(figsize=(6,6))
plt.pie(gender_count, labels=gender_count.index, autopct='%1.1f%%', startangle=90, colors=['pink','lightblue'])
plt.title("Gender Distribution of Students")
plt.show()

# ---------- 3️⃣ Line graph: Total marks of each student ----------
plt.figure(figsize=(8,5))
plt.plot(df['Name'], df['Total'], marker='o', linestyle='-', color='purple')
plt.title("Total Marks of Each Student")
plt.xlabel("Student Name")
plt.ylabel("Total Marks")
plt.grid(True, linestyle='--', alpha=0.6)
plt.show()