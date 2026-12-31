import pandas as pd 
import numpy as np 
import matplotlib.pyplot as plt 
data = pd.read_csv('bookstore_sales_data.csv')

# Q1. NumPy conversion (5 marks)
# 1. Convert the book_price column into a NumPy array.
# 2. Display the first five values.
# 3. Display the shape of the array

book_price_np = data['book_price'].to_numpy()
book_price_np = pd.DataFrame(book_price_np)
print(book_price_np.head())
print(book_price_np.shape)

# Filtering using Pandas (5 marks)
# 1. Filter records where book_price is greater than 400.
# 2. Display the filtered records.
# 3. Count the number of orders in each category in the filtered dataset.

data = pd.DataFrame(data)
filtered = data[data['book_price']>400]
print(filtered)
print(filtered['category'].value_counts())

# Q3. Statistical analysis (5 marks)
# Using NumPy:
# 1. Calculate the mean of all numerical columns.
# 2. Calculate the median.
# 3. Calculate the standard deviation.
# 4. Store all results in a Pandas DataFrame.
# 5. Display the statistical summary.

num_data = data[['book_price','quantity','rating']]
mean = np.mean(num_data,axis=0)
median = np.median(num_data,axis=0)
sd = np.std(num_data,axis=0)

stats = (
    {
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
# 1. Group the dataset by category.
# 2. Calculate the average book_price, quantity and rating for each category.
# 3. Identify the category with the highest average book price.
categories = data.groupby('category')[['book_price','quantity','rating']].mean()
print(categories)
highest = categories['book_price'].idxmax()
print("Cateogry with the highest avg book price: ",highest)


# Create a bar graph showing:
# 1. Total quantity of books sold in each category.
# 2. Give each bar a different color.
# 3. Add a suitable title.
# 4. Add X-axis and Y-axis labels.

category_sales = data.groupby('category')['quantity'].sum()
print(category_sales)
plt.figure(figsize=(8,5))
plt.bar(category_sales.index,category_sales.values,color=["red",'green','yellow'])
plt.title("Total quantity as per category")
plt.xlabel("Total Quantity")
plt.ylabel("Category")
plt.show()

