# import modules
# this file is used to execute all the funcitons in this at a time

from src.load_data import load_data
from src.preprocessing import *
from src.analysis import *
from src.visualization import *
from src.report import generate_report

# create the requried folder
os.makedirs("images",exist_ok=True)
os.makedirs("reports",exist_ok=True)

# load the dataset
print("\n" + "=" * 60)
print("Loading Dataset")
print("=" *60)

df = load_data("data/employee_data.csv")

# Data preprocessing
print("\n" + "=" *60)
print("DATA PREPROCESSING")
print("=" *60)

dataset_info(df)

check_missing_values(df)

check_duplicates(df)

df= remove_duplicates(df)

save_clean_data(df)

# Business analysis
print("\n" + "=" * 60)
print("BUSINESS ANALYSIS")
print("=" *60)

average_salary(df)

highest_salary(df)

lowest_salary(df)

department_salary(df)

city_salary(df)

education_salary(df)

gender_salary(df)

performance_count(df)

top_5_salary(df)

smallest_5_salary(df)

# Data visualization
print("\n" + "=" * 60)
print("GENERATING VISUALITIONS")
print("=" * 60)

age_distribution(df)

salary_distribution(df)

department_count(df)

gender_count(df)

workmode_count(df)

performance_count(df)

education_count(df)

salary_boxplot(df)

age_boxplot(df)

experience_vs_salary(df)

department_salary(df)

department_pie(df)

city_salary(df)

# Generate PDF Report

print("\n" + "=" * 60)
print("Generate PDF report")
print("="*60)

generate_report(df)

# Project Completed
print("\n" + "=" * 60)
print("Project Completed successfully")
print("=" * 60)
