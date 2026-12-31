import pandas as pd
import numpy as np 
import matplotlib.pyplot as plt

data = pd.read_csv('employee_performance.csv')

# Q1. NumPy conversion (5 marks)
# 1. Convert monthly_salary into a NumPy array.
# 2. Display the first five values.
# 3. Display the array shape.

monthly_sal_np = data['monthly_salary'].to_numpy()
monthly_sal_np = pd.DataFrame(monthly_sal_np)
print(monthly_sal_np.head())
print(monthly_sal_np.shape)

# Q2. Pandas filtering (5 marks)
# 1. Filter employees whose monthly salary is greater than ₹60,000.
# 2. Display the filtered records.
# 3. Count employees in each department in the filtered dataset.

data = pd.DataFrame(data)
filtered = data[data['monthly_salary']>60000]
print(filtered)
print(filtered['department'].value_counts())

# Q3. Statistical analysis (5 marks)
# Using NumPy:
# 1. Calculate mean of numerical columns.
# 2. Calculate median.
# 3. Calculate standard deviation.
# 4. Store results in a Pandas DataFrame.
num_data = data[['monthly_salary','projects_completed']]
mean = np.mean(num_data,axis=0)
median = np.median(num_data,axis=0)
sd = np.std(num_data,axis=0)

stats=pd.DataFrame(
    {
        "mean":mean,
        "median":median,
        "sd":sd
    }
),
index = num_data.columns
print("Statistics")
print(stats)

# GroupBy analysis (5 marks)
# 1. Group employees by department.
# 2. Calculate average monthly salary, experience and performance rating.
# 3. Identify the department with the highest average performance rating.

departments = data.groupby('department')[['monthly_salary','experience_years','performance_rating']].mean()
print(departments)
highest = departments['performance_rating'].idxmax()
print("Dept with highest avg performance rating: ",highest)

# Q5. Matplotlib visualization (5 marks)
# Create a bar graph showing:
# 1. Total projects completed by each department.
# 2. Different colors for each bar.
# 3. Suitable title.
# 4. X-axis and Y-axis labels.

total_projects = data.groupby('department')['projects_completed'].sum()
plt.figure(figsize=(8,5))
plt.bar(total_projects.index,total_projects.values,color=('red','green','blue'))
plt.title("Projects-departments")
plt.xlabel("Departments")
plt.ylabel("Projects")
plt.show()


