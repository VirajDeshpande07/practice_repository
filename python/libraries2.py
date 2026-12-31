import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data = pd.read_csv('student_performance.csv')
# print(data)

# q1. convert maths column into numpy array
maths_np = data['maths'].to_numpy()
maths_np = pd.DataFrame(maths_np)
print(maths_np.head())
print(maths_np.shape)

# Q2. Filtering using Pandas (5 Marks)
# 1. Filter all students whose maths marks are greater than 75.
# 2. Display the filtered records.
# 3. Count the number of students belonging to each class in the filtered dataset.
data = pd.DataFrame(data)
filtered = data[data['maths']>75]
print(filtered)
print(filtered["class"].value_counts())

# Q3. Statistical analysis (5 Marks)
# Using NumPy:
# 1. Calculate the mean of all numerical columns.
# 2. Calculate the median of all numerical columns.
# 3. Calculate the standard deviation of all numerical columns.
# 4. Store the results in a Pandas DataFrame.
# 5. Display the statistical summary.
num_data = data[['maths','science','english','computer']]
mean = np.mean(num_data,axis=0)
median = np.median(num_data,axis=0)
sd = np.std(num_data,axis=0)

stats = pd.DataFrame(
    {
        "mean":mean,
        "median":median,
        "sd":sd
    },
index = num_data.columns
)
print("Statistics")
print(stats)

# Using Pandas:
# 1. Group the dataset based on the class column.
# 2. Calculate the average marks in Maths, Science, English and Computer for each class.
# 3. Identify which class has the highest average Maths marks.
classes = data.groupby('class')[
    ['maths','science','english','computer']
].mean()
print(classes)
highest = classes['maths'].idxmax()
print("Class with highest avg marks in maths: ",highest)

# Create a bar graph to compare the average Science marks of classes A, B and C.

# Requirements:
# 1. Calculate average Science marks class-wise using Pandas.
# 2. Create a bar graph using Matplotlib.
# 3. Give each class a different colour.
# 4. Add a suitable graph title.
# 5. Add X-axis and Y-axis labels.
# 6. Display the graph.
avg_science_mars=data.groupby('class')['science'].mean()
plt.figure(figsize=(8,5))
plt.bar(avg_science_mars.index,avg_science_mars.values,color=["red","yellow","green"])
plt.title("Average Science marks")
plt.xlabel("Class")
plt.ylabel("Average Science Marks")
plt.show()

