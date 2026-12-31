import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data = pd.read_csv('retail_sales_data.csv')
# print(data)

#q1 convert the units sold into numpy array
units_sold_np = data['units_sold'].to_numpy()
units_sold_np = pd.DataFrame(units_sold_np)
print(units_sold_np.head())
print(units_sold_np.shape)

# Q2. Filtering using Pandas (5 marks)
# 1. Filter all records where units_sold is greater than 7.
# 2. Display the filtered records.
# 3. Count how many sales records belong to each region in the filtered dataset.
data = pd.DataFrame(data)
filtered = data[data['units_sold']>7]
print(filtered)
print(filtered['region'].value_counts())

# Q3. Statistical analysis (5 marks)
# Using NumPy:
# 1. Calculate the mean of all numerical sales columns.
# 2. Calculate the median.
# 3. Calculate the standard deviation.
# 4. Store the results in a Pandas DataFrame.
# 5. Display the statistical summary.
num_data = data[['units_sold','unit_price','discount_pct']]
mean = np.mean(num_data,axis=0)
median = np.median(num_data,axis=0)
sd = np.std(num_data,axis=0)

stats=pd.DataFrame({
    "mean":mean,
    "median":median,
    "sd":sd
}
),
index = num_data.columns
print("Statistics")
print(stats)

# Q4. GroupBy analysis (5 marks)
# Using Pandas:
# 1. Group the dataset based on the region column.
# 2. Calculate the average units_sold and unit_price for each region.
# 3. Identify which region has the highest average units sold.

regions = data.groupby('region')[
    ['units_sold','unit_price']
].mean()
print(regions)
highest = regions['units_sold'].idxmax()
print("Region having highest avg units sold: ",highest)

# Q5. Matplotlib visualization (5 marks)
# Create a bar graph showing:
# 1. Average units sold by each region.
# 2. Give each bar a different color.
# 3. Add a suitable title.
# 4. Label the X-axis and Y-axis.

avg_units_sold = data.groupby('region')['units_sold'].mean()
plt.figure(figsize=(8,5))
plt.bar(avg_units_sold.index,avg_units_sold.values,color=("red","green","blue"))

plt.title("Units v/s region")
plt.xlabel("Avg_units_sold")
plt.ylabel("Regions")
plt.show()
