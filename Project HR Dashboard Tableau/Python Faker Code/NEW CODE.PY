# HR Dataset Generator (8950 Records)

import pandas as pd
import numpy as np
import random
from datetime import timedelta
from faker import Faker

fake = Faker()

NUM_RECORDS = 8950

# -----------------------------
# Predefined Data
# -----------------------------

states_cities = {
    "California": ["Los Angeles", "San Diego", "San Jose"],
    "Texas": ["Houston", "Dallas", "Austin"],
    "New York": ["New York City", "Buffalo", "Albany"],
    "Florida": ["Miami", "Orlando", "Tampa"],
    "Illinois": ["Chicago", "Springfield"]
}

departments = {
    "HR": 0.12,
    "IT": 0.28,
    "Finance": 0.18,
    "Sales": 0.22,
    "Marketing": 0.12,
    "Operations": 0.08
}

job_titles = {
    "HR": {"HR Manager": 0.3, "HR Specialist": 0.4, "Recruiter": 0.3},
    "IT": {"Software Engineer": 0.4, "Data Analyst": 0.25, "DevOps Engineer": 0.2, "IT Support": 0.15},
    "Finance": {"Accountant": 0.5, "Financial Analyst": 0.3, "Finance Manager": 0.2},
    "Sales": {"Sales Executive": 0.5, "Sales Manager": 0.3, "Account Manager": 0.2},
    "Marketing": {"Marketing Specialist": 0.5, "Content Strategist": 0.3, "SEO Analyst": 0.2},
    "Operations": {"Operations Manager": 0.4, "Logistics Coordinator": 0.4, "Supply Chain Analyst": 0.2}
}

education_map = {
    "HR Manager": ["Master", "Bachelor"],
    "HR Specialist": ["Bachelor"],
    "Recruiter": ["Bachelor"],
    "Software Engineer": ["Bachelor", "Master"],
    "Data Analyst": ["Bachelor", "Master"],
    "DevOps Engineer": ["Bachelor", "Master"],
    "IT Support": ["Diploma", "Bachelor"],
    "Accountant": ["Bachelor"],
    "Financial Analyst": ["Bachelor", "Master"],
    "Finance Manager": ["Master"],
    "Sales Executive": ["Bachelor"],
    "Sales Manager": ["Bachelor", "Master"],
    "Account Manager": ["Bachelor"],
    "Marketing Specialist": ["Bachelor"],
    "Content Strategist": ["Bachelor"],
    "SEO Analyst": ["Bachelor"],
    "Operations Manager": ["Bachelor", "Master"],
    "Logistics Coordinator": ["Diploma", "Bachelor"],
    "Supply Chain Analyst": ["Bachelor"]
}

salary_ranges = {
    "HR Manager": (70000, 90000),
    "HR Specialist": (45000, 60000),
    "Recruiter": (40000, 55000),
    "Software Engineer": (80000, 120000),
    "Data Analyst": (65000, 95000),
    "DevOps Engineer": (85000, 125000),
    "IT Support": (40000, 60000),
    "Accountant": (55000, 75000),
    "Financial Analyst": (65000, 90000),
    "Finance Manager": (85000, 110000),
    "Sales Executive": (50000, 80000),
    "Sales Manager": (75000, 105000),
    "Account Manager": (65000, 90000),
    "Marketing Specialist": (50000, 70000),
    "Content Strategist": (55000, 75000),
    "SEO Analyst": (50000, 70000),
    "Operations Manager": (75000, 105000),
    "Logistics Coordinator": (45000, 65000),
    "Supply Chain Analyst": (60000, 85000)
}

hire_year_probs = {
    2015:0.07, 2016:0.08, 2017:0.10, 2018:0.12, 2019:0.14,
    2020:0.10, 2021:0.12, 2022:0.11, 2023:0.09, 2024:0.07
}

termination_year_probs = {
    2015:0.05, 2016:0.07, 2017:0.10, 2018:0.12, 2019:0.14,
    2020:0.13, 2021:0.12, 2022:0.10, 2023:0.09, 2024:0.08
}

performance_levels = ["Excellent", "Good", "Satisfactory", "Needs Improvement"]
performance_probs = [0.15, 0.45, 0.30, 0.10]

# -----------------------------
# Helper Functions
# -----------------------------

def random_state_city():
    state = random.choice(list(states_cities.keys()))
    city = random.choice(states_cities[state])
    return state, city


def generate_hire_date():
    year = np.random.choice(list(hire_year_probs.keys()), p=list(hire_year_probs.values()))
    start = pd.Timestamp(f"{year}-01-01")
    end = pd.Timestamp(f"{year}-12-31")
    return fake.date_between(start_date=start, end_date=end)


def generate_birth_date(hire_date):
    age = random.randint(22, 60)
    birth = pd.Timestamp(hire_date) - pd.DateOffset(years=age)
    return birth.date()


def select_department():
    return np.random.choice(list(departments.keys()), p=list(departments.values()))


def select_job_title(dept):
    titles = list(job_titles[dept].keys())
    probs = list(job_titles[dept].values())
    return np.random.choice(titles, p=probs)


def get_salary(title):
    low, high = salary_ranges[title]
    return random.randint(low, high)


def adjusted_salary(base_salary, gender, education, age):
    multiplier = 1

    if gender == "Female":
        multiplier *= 1.02

    if education == "Master":
        multiplier *= 1.08

    if age > 40:
        multiplier *= 1.05

    return round(base_salary * multiplier, 2)


def generate_termination(hire_date):

    if random.random() > 0.112:
        return None

    year = np.random.choice(list(termination_year_probs.keys()),
                            p=list(termination_year_probs.values()))

    start = pd.Timestamp(f"{year}-01-01")
    end = pd.Timestamp(f"{year}-12-31")

    termination = fake.date_between(start_date=start, end_date=end)

    if termination < hire_date + timedelta(days=180):
        termination = hire_date + timedelta(days=180)

    return termination

# -----------------------------
# Generate Dataset
# -----------------------------

data = []

for i in range(NUM_RECORDS):

    emp_id = f"EMP{i+1:05d}"

    gender = np.random.choice(["Female", "Male"], p=[0.46, 0.54])

    first_name = fake.first_name_female() if gender == "Female" else fake.first_name_male()
    last_name = fake.last_name()

    state, city = random_state_city()

    hire_date = generate_hire_date()
    birth_date = generate_birth_date(hire_date)

    dept = select_department()
    title = select_job_title(dept)

    education = random.choice(education_map[title])

    performance = np.random.choice(performance_levels, p=performance_probs)

    overtime = np.random.choice(["Yes", "No"], p=[0.30, 0.70])

    salary = get_salary(title)

    age = (pd.Timestamp(hire_date) - pd.Timestamp(birth_date)).days // 365

    adj_salary = adjusted_salary(salary, gender, education, age)

    termination = generate_termination(hire_date)

    data.append([
        emp_id, first_name, last_name, gender,
        state, city, hire_date,
        dept, title, education,
        performance, overtime, salary,
        birth_date, termination, adj_salary
    ])

# -----------------------------
# Create DataFrame
# -----------------------------

columns = [
    "Employee ID", "First Name", "Last Name", "Gender",
    "State", "City", "Hire Date",
    "Department", "Job Title", "Education Level",
    "Performance Rating", "Overtime", "Salary",
    "Birth Date", "Termination Date", "Adjusted Salary"
]

df = pd.DataFrame(data, columns=columns)

# -----------------------------
# Save CSV
# -----------------------------

file_path = "/Users/biowar/hr_dataset_8950_records.csv"

df.to_csv(file_path, index=False)

print("Dataset generated successfully")
print("Total rows:", len(df))
print("Saved at:", file_path)
print(df.head())