import pandas as pd 

def dataset_info(df):
    print("\n============First 5 row============")
    print(df.head())

    print("\n============Last 5 row============")
    print(df.tail())

    print("============Dataset info============")
    print(df.info())

    print("\n============Dataset Shape============")
    print(df.shape)

    print("\n============Columns============")
    print(df.columns)

    print("\n============Data Types============")
    print(df.dtypes)

    print("\n============Statistical summary============")
    print(df.describe())

def check_missing_values(df):
    print("\n============Check missing values============")
    print(df.isnull().sum())

def check_duplicates(df):
    print("\n============Duplicated Records============")
    print(df.duplicated().sum())

def remove_duplicates(df):
    df = df.drop_duplicates()
    return df

def save_clean_data(df):
    df.to_csv("data/employee_cleaned.csv",index=False)
    print("\n cleaned dataset saved successfully")
