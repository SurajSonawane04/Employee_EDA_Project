def average_salary(df):
    print("\n Average Salary")
    print(df["Salary"].mean())

def highest_salary(df):
    print("\n Highest Salary")
    print(df["Salary"].max())

def lowest_salary(df):
    print("\n Lowest Salary")
    print(df["Salary"].min())

def department_salary(df):
    print("\n Average salary by department")
    print(df.groupby("Department")["Salary"].mean())

def city_salary(df):
    print("\n Average salary by city")
    print(df.groupby("City")["Salary"].mean())

def gender_salary(df):
    print("\n Average salary by gender")
    print(df.groupby("Gender")["Salary"].mean())

def education_salary(df):
    print("\n Average salary by education")
    print(df.groupby("Education")["Salary"].mean())

def performance_count(df):
    print("\n Performance count")
    print(["Performance"].value_counts())

def top_5_salary(df):
    print("\n Top 5 salary")
    print(df.nlargest(5,"Salary"))

def smallest_5_salary(df):
    print("\n Bottom 5 Lowet paid Employee")
    print(df.nsmallest(5,"Salary"))    