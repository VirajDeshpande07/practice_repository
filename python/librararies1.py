import pandas as pd 
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv("iris_sample.csv")
# print(df)

# //1.	Convert the sepal_length column of the Iris dataset into a NumPy array.
# Display the first five elements and the shape of the resulting array (2M)
sepal_np = df['sepal_length'].to_numpy()
sepal_np = pd.DataFrame(sepal_np)
print("First 5 records: ",sepal_np.head())
print("Shape: ",sepal_np.shape)


# 2.	Using Pandas, perform the following operations: (5 M)
# a. Filter all records where petal_length is greater than 4.5.
# b. Display the filtered records.
# c. Count the number of flowers belonging to each species in the filtered dataset.
df = pd.DataFrame(df)
filtered = df[df['petal_length']>4.5]
print(filtered)
print(df['species'].value_counts())


# 3.	Calculate the following statistical measures for all four numerical columns using NumPy: (5 M)
# a. Mean
# b. Median
# c. Standard deviation
num_data = df.iloc[:,:4]

mean = np.mean(num_data,axis=0)
median = np.median(num_data,axis=0)
sd = np.std(num_data,axis=0)

stats = pd.DataFrame(
    {
        "Mean":mean,
        "Median":median,
        "Standard Deviation":sd
    },
index=num_data.columns
)
print("Statistics: ")
print(stats)

# a. Group the dataset based on the species column.
# b. Calculate the average sepal length, sepal width, petal length and petal width for  each species.
# c. Identify the species having the highest average petal length.

species = df.groupby('species')[
    ['sepal_length','sepal_width','petal_length','petal_width']
].mean()
print(species)
highest = species['petal_length'].idxmax()
print("Species with highest petal length:",highest)


# 4.	Create a bar graph to compare the average petal length of the three species of Iris flowers. (8M)
# a.	Calculate the average petal length for each species using Pandas.
# b.	Create a bar graph using Matplotlib.
# c.	Display different colours for each species.
# d.	Add a suitable title, X-axis label, Y-axis label.

avg_petal_length=df.groupby('species')['petal_length'].mean()
plt.figure(figsize=(8,5))
plt.bar(avg_petal_length.index,avg_petal_length.values,color=["red","yellow","blue"])
plt.title("Avg petal length")
plt.xlabel("Iris species")
plt.ylabel("Avg petal length")
plt.show()
