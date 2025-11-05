import pandas as pd

# 1. Data Creation
print("it is 2D series")

data={'name':['alice','bob'],'age':[25,30],'marks':[50,55]}
df=pd.DataFrame(data)
print(df)
print()

# pd.Series()
print("it is the 1D series")

s=pd.Series([10,20,30,40],index=['a','b','c','d'])  #1D labeled array 
print(s)
print()


# 2. Data Input / Output
print("Data Inputs & Outputs ")

df_read = pd.read_csv("./order.csv") 
df = pd.read_csv("./students_extra.csv")   # adjust path as needed')
print(df_read)
print(df)
print()


# 3. Data Inspection
# DataFrame.head() / tail()
print("using data inspection head and tail ")

df_read = pd.read_csv("./order.csv") 
df = pd.read_csv("./students_extra.csv")   
print(df_read)
print(df.head(5))
print(df.tail(5))
print()



# DataFrame.info()
print("info of the data")

df = pd.read_csv("./students_extra.csv")   
print(df.info())
print()

# DataFrame.describe()
print("describe of the data ")

df = pd.read_csv("./students_extra.csv")   
print(df.describe())
print()


# DataFrame.shape / columns / index / dtypes

df = pd.read_csv("./students_extra.csv")

print("shape of the data")
print(df.shape)
print()

print("index of the data")
print(df.index)
print()

print("colums of the data")
print(df.columns)
print()

print("datatype of the given data")
print(df.dtypes)
print()


# 4. Selection & Access
# loc[]
df = pd.read_csv("./order.csv")
print("sepecif id of the data")   
print(df.loc[2,'order_id'])
print()
print(" only the order id and region")
print(df.loc[:,['order_id','region']])
print()
print("quantity which is profit greater than 40")
print(df.loc[df['profit']>40,'quantity'])
print()


# iloc[]
print("using the integer location at specifc index")
print(df.iloc[0,0])
print()
print("using the slicing of the integer location")
print(df.iloc[0:3, 1:3])
print()

# at / iat
print("using at with the label and iat as the integer")
df.at[1,'region']
print(df.iat[1,1])
print()


# DataFrame.get() / Series.get()
print("returns the default for missing lables")
val = df.get('missing_col', 'default')
print(val)


# 5. Filtering & Masking

df=pd.read_csv("./out.csv")
print(df)

# Boolean indexing
print("filter row with the boolean condition")
print(df[(df['Attendance']>85) & (df['Sports']=='Football')])
print()

# isin()
print("filter rows where column value is in a list-like")
print(df[df['Group'].isin(['Art','Music'])])
print()

# Between()
print("filter values between left and wright inclusive")
print(df[df['StudentID'].between(5,9)])
print()

# isnull() / notnull()
print("decting missing values  like NaN or None")
print(df['Attendance'].isnull())
print(df['Attendance'].notnull())
print()

# Data Cleaning
#dropna()
print("drop rows or columns with missing values")
print("df.dropna(inplace=True)")
print()

#fillna()
print("fill missing values with a scalar, method or dict")
print("df.fillna({'Age':0, 'Name':'Unknown'})")
print()

#replace
print("replace specified values throughout dataframe")
df=pd.read_csv("./order.csv")
print(df.replace(to_replace="South", value="Something")["region"])
print()



#creating dataframe
print("creating the another dataframe")
heros={
    "name0":["prabhas","mahesh babu","AA","ram charan"],
    "hit":["bb-2","busines man","vedham","chirutha"]
}
print(heros)
print()


#using get
print("using with get the particular column from the given data")
df=pd.read_csv("./order.csv")
print(df.get("region"))
print()


#query
print("using the query printing particular shipmode and region")
print(df.query('ship_mode=="Second Class" and region=="South"'))
print()




#reading the another data file 
df=pd.read_csv("./netflix.csv")
print(df)
print(df.info())
print()



#changing type using astype
print("changeing the data from the one type to the another type ")
df["Duration"]=df["Duration"].astype(float)
df["Votes"]=df["Votes"].astype(str)
print(df.info())
print()


#rename
print("renaming the column name from old new name")
df.rename(columns={"Duration":"Dur"},inplace=True)
print(df)
print()



#sorting()
print("using sorting desecding and asceding order of the particular column")
df=pd.read_csv("./netflix.csv")
new=df.sort_values(by="Rating",ascending=True)
print(new)
print()


new1=df.sort_values(by="Release_Year",ascending=False)
print(new1)
print()


# user=input("Enter the category: ")
# order=bool(input("Asc or Desc :"))
# new_1=df.sort_values(by=user,ascending=order)
# print(new_1)


#valucounts()
print("count of the rating values ")
df=pd.read_csv("./netflix.csv")
print(df["Rating"].value_counts())
print()



#groupby()
print("grouping the 2 colums or more ")
print(df.groupby("Genre")["Rating"].mean())
print(df.groupby("Genre")["Votes"].sum())
print()


#join()

#merge()
print("merging the 2 dataset ")
df_2=pd.read_csv("./netflix_extra.csv")
print(df_2)
print("full join")
print(df.merge(df_2,on="Title"))
print("inner join")
print(pd.merge(df,df_2,on="Title",how="inner"))
print("left join")
print(pd.merge(df,df_2,on="Title",how="left"))
print("right join")
print(pd.merge(df,df_2,on="Title",how="right"))
print("cross join")
print(pd.merge(df,df_2,how="cross"))
print()



#concat
print("concating the to data set")
print(pd.concat([df,df_2]))
print(pd.concat([df,df_2],axis=1))
print(pd.concat([df,df_2],axis=0))
print()



df = pd.read_csv('employee_data.csv')
print(df)   
# 8. Aggregation & Statistics
# Purpose: Perform numeric summaries like totals, averages, and counts.

print(df['Salary'].sum())      # Total salary
print(df['Salary'].mean() )    # Average salary
print(df['Salary'].median() )  # Middle salary value
print(df['Salary'].std())      # Standard deviation
print(df['Salary'].min() )     # Minimum salary
print(df['Salary'].max() )     # Maximum salary
print(df['Salary'].count() )   # Number of entries


# Example:

# total_salary = df['Salary'].sum()
# avg_salary = df['Salary'].mean()


# value_counts()
# Count how many times each unique value appears.

print(df['City'].value_counts())


# Output Example:

# Chicago     2
# New York    2
# Boston      1


# To get percentages, use:

print(df['City'].value_counts(normalize=True))

# groupby()
# Group rows by column(s) and apply aggregation.

print(df.groupby('Department')['Salary'].sum())


# Output Example:
# Department
# Finance    61000
# HR        100000
# IT        140000


# agg()
# Apply multiple aggregation functions at once.

print(df.agg({'Salary': ['sum', 'mean'], 'Age': ['min', 'max']}))

# pivot_table()
# Create Excel-style pivot tables.

print(pd.pivot_table(df, values='Salary', index='Department', columns='City', aggfunc='mean', fill_value=0))



# 10. Reshaping & Pivoting
# pivot()
# Convert long data → wide format.

print(df.pivot(index='Name', columns='Department', values='Salary'))

# melt()
# Convert wide → long format.

print(pd.melt(df, id_vars=['Name'], value_vars=['Age', 'Salary'], var_name='Attribute', value_name='Value'))

# stack() / unstack()
# Convert between index levels and columns.

stacked = df.set_index(['EmpID', 'Department', 'City']).stack()
unstacked = stacked.unstack()
print(stacked)
print(unstacked)
# transpose (T)
# Flip rows ↔ columns.

print(df.T)

# 11. Index Operations
# set_index()
# Set a column as index.

print(df.set_index('EmpID', inplace=True))

# reset_index()
# Reset back to default numeric index.

print(df.reset_index(inplace=True))

# reindex()
# Reorder or align to a new index.

df.reindex([104, 103, 105])

# sort_index()
# Sort by index values.

df.sort_index(ascending=True)

# 12. Time Series
# to_datetime()
# Convert column to datetime.
import matplotlib.pyplot as plt

# Read CSV
df = pd.read_csv("employee_data.csv")

# Convert JoinDate to datetime
df['JoinDate'] = pd.to_datetime(df['JoinDate'], errors='coerce')

#Set as DatetimeIndex
df.set_index('JoinDate', inplace=True)

# Resample monthly (use 'ME' instead of 'M')
monthly_sum = df.resample('ME').sum(numeric_only=True)
print("\n Monthly Totals ")
print(monthly_sum)

#Copy DataFrame (correct way)
df_copy = df.copy()
print("\n Copied DataFrame ")
print(df_copy)

#Plot monthly salary trend
plt.figure(figsize=(8,4))
plt.plot(monthly_sum.index, monthly_sum['Salary'], marker='o', color='orange')
plt.title("Monthly Salary Sum")
plt.xlabel("Month")
plt.ylabel("Total Salary")
plt.grid(True)
plt.show()


# 12. Time Series Operations
print("\n Resample (Monthly Totals) ")
print(df.resample('ME').sum(numeric_only=True))

# Shift
df['PrevSalary'] = df['Salary'].shift(1)
print("\n After Shift (PrevSalary) ")
print(df[['Salary', 'PrevSalary']])

# Rolling
df['RollingMean'] = df['Salary'].rolling(window=2).mean()
print("\n Rolling Mean (2-window) ")
print(df[['Salary', 'RollingMean']])

# 13. Apply & Transformations
df['NextAge'] = df['Age'].apply(lambda x: x + 1)
print("\n NextAge using apply() ")
print(df[['Age', 'NextAge']])

df['DeptFull'] = df['Department'].map({
    'HR': 'Human Resources',
    'IT': 'Information Tech',
    'Finance': 'Finance'
})
print("\n DeptFull using map() ")
print(df[['Department', 'DeptFull']])

df['AgeZScore'] = df.groupby('Department')['Age'].transform(lambda x: (x - x.mean()) / x.std())
print("\n AgeZScore using transform() ")
print(df[['Department', 'Age', 'AgeZScore']])

def add_bonus(data):
    data['Bonus'] = data['Salary'] * 0.1
    return data

df = df.pipe(add_bonus)
print("\n Bonus added using pipe() ")
print(df[['Name', 'Salary', 'Bonus']])

# 14. Visualization
print("\n Plotting Salary Bar Chart ")
df.plot(x='Name', y='Salary', kind='bar', title='Salary by Employee')
plt.show()

print("\n Plotting Age Pie Chart ")
df['Age'].plot(kind='pie', title='Employee Age Distribution')
plt.show()

# 15. String & Text Operations
print("\n String Operations ")
print("Names in uppercase:\n", df['Name'].str.upper())
print("\nCities containing 'New':\n", df['City'].str.contains('New'))
print("\nDepartments replaced 'IT' → 'Tech':\n", df['Department'].str.replace('IT', 'Tech'))

df['Code'] = ['NY101', 'CH202', 'CH303', 'NY404', 'BO505']
df['CityCode'] = df['Code'].str.extract(r'([A-Z]+)')
print("\n Extracted City Codes ")
print(df[['Code', 'CityCode']])

# 16. Duplicates & Missing Detection
print("\n Missing Salaries ")
print(df[df['Salary'].isnull()])

print("\n Duplicate Names ")
print(df[df.duplicated(subset=['Name'])])

# 17. Miscellaneous Utilities
print("\n Deep Copy of DataFrame ")
df_copy = df.copy()
print(df_copy)

print("\n Memory Usage (bytes per column) ")
print(df.memory_usage(deep=True))

arr = df[['Age', 'Salary']].to_numpy()
print("\n Numpy Array of Age & Salary ")
print(arr)

df.eval('TotalIncome = Salary * 12', inplace=True)
print("\n Total Income (Evaluated Expression) ")
print(df[['Name', 'Salary', 'TotalIncome']])

print("\n Query: Salary > 60000 and City == 'Chicago' ")
print(df.query('Salary > 60000 and City == "Chicago"'))
