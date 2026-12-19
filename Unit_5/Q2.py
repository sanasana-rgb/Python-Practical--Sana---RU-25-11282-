import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": ["A","B","C","D","E","F","G","H","I","J"],
    "Python": [80,70,90,60,85,75,65,95,55,88],
    "Java": [75,80,85,65,90,70,60,92,58,82],
    "DSA": [85,75,80,70,88,78,68,90,60,85],
    "AI": [90,80,85,75,92,82,70,95,65,88],
    "Maths": [70,85,75,80,90,65,72,88,60,95]
}

df = pd.DataFrame(data)

subjects = ["Python","Java","DSA","AI","Maths"]

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / 5

def grade(p):
    if p >= 90:
        return "A"
    elif p >= 80:
        return "B"
    elif p >= 70:
        return "C"
    elif p >= 60:
        return "D"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(grade)

print(df)

# Subject averages
avg = df[subjects].mean()
print("Subject Averages:\n", avg)

# Bar Chart
avg.plot(kind="bar", title="Subject Average Marks")
plt.ylabel("Marks")
plt.grid()
plt.tight_layout()
plt.savefig("bar_chart.png")
plt.show()

# Pie Chart
df["Grade"].value_counts().plot(
    kind="pie", autopct="%1.1f%%",
    title="Grade Distribution"
)
plt.ylabel("")
plt.tight_layout()
plt.savefig("pie_chart.png")
plt.show()

# Histogram
plt.hist(df["Percentage"], bins=5, edgecolor="black")
plt.title("Student Percentage Distribution")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.grid()
plt.tight_layout()
plt.savefig("histogram.png")
plt.show()
