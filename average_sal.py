# Basic Function
def greet():
    print("Welcome to Data Analytics")
greet()

def test_function(): 
    print('hello')
    test=1+2
    print(test)
test_function()

# Function with Parameters 
def greet(name):
    print(f"Welcome to Data Analytics, {name}!")
greet("Alice")

def add_numbers(a, b):
    return a + b
add_numbers(5, 10)

def add_number(c, d):
    return c + d
result = add_number(6, 2)
print(result)

def add_numb(g, h):
    return g + h
result = add_numb(4, 7)
print("The sum is", result)
print(f"The sum is {result}")

def calculator(num1,num2): 
    result=num1+num2
    print(result) 
calculator(2,3)
calculator(2,3)           
calculator(10,20)
calculator(15,35)       

def better_calculator(num1,num2,operation):
	if operation=='plus':
		result=num1+num2
		print(f'{num1}+{num2}={result}')
	elif operation=='minus':
		result=num1-num2
		print(f'{num1}-{num2}={result}')
better_calculator(1,2,'minus')
better_calculator(4134,100,'plus')

def number_squared(num):
    print(num**2)
number_squared(5)

def number_squared_cust(number, power):
    print(number**power)
number_squared_cust(5, 3)

# Functions with Default Parameters
def greet(name="Data Analyst"):
    print(f"Welcome to Data Analytics, {name}!")
greet()

def min_max(numbers):
    return min(numbers), max(numbers)
numbers = [3, 7, 1, 9, 5]
min_max(numbers)

def min_max(numbers):
    return min(numbers), max(numbers)
numbers = [3, 7, 1, 9, 5]
min_value, max_value = min_max(numbers)
print(f"Minimum: {min_value}, Maximum: {max_value}")


# Functions and Arbitrary Number of Arguments
def figures(*number):
    print(number[0]*number[1])
figures(5,6,1,2,8)

def figures(*number):
    print(number[0]*number[1])
fig = (5,6,1,2,8)
figures(*fig)

# Functions and Keyword Arguments
def display_info(name, age):
    print(f"Name: {name}, Age: {age}")
display_info(name="Alice", age=30)

def add_numbers(a=2, b=5):
    return a + b
add_numbers()

def number_squared_cust(number, power):
    print(number**power)
number_squared_cust(power=5, number=3)

# Functions and Arbitrary Keyword Arguments
def display_info(**info):
    for key, value in info.items():
        print(f"{key}: {value}")    
display_info(name="Alice", age=30, city="New York")

def number_kwarg(**number):
    print("My number is: " + number["integer"] + " My other number: " + number["integer2"])
number_kwarg(integer="2309", integer2="349")

def number_kwarg(**number):
    print(f"My number is: {number['integer']} My other number: {number['integer2']}")
number_kwarg(integer="2309", integer2="349")

# Functions with Simple Data Analysis
def calculate_average(numbers):
    return sum(numbers) / len(numbers)
numbers = [70, 80, 90, 85]
avg = calculate_average(numbers)
print(avg)

# Variables 
name = "Fred"
age = 50
print(f"My name is {name} and I am {age} years old.")

num1 = 10
num2 = 5
print(f"The sum of {num1} and {num2} is {num1 + num2}.")



# Real Data Analytics Scenario

import pandas as pd

def clean_salary_data(df):
    df = df.dropna(subset=["Salary"])
    df["Salary"] = df["Salary"].astype(float)
    df["Salary_After_Tax"] = df["Salary"] * 0.8
    return df

data = {
    "Name": ["Alice", "Bob", "Charlie"],
    "Salary": [50000, None, 70000]
}

df = pd.DataFrame(data)

cleaned_df = clean_salary_data(df)
print(cleaned_df)

# What this function does:
# Removes missing salary
# Converts salary to float
# Calculates after-tax salary
# Returns cleaned dataset

# More Complex (Modular Analytics Pipeline)
def load_data():
    return pd.read_csv("sales.csv")

def clean_data(df):
    df = df.dropna()
    return df

def analyze_data(df):
    return df.groupby("Region")["Revenue"].sum()

def main():
    df = load_data()
    df = clean_data(df)
    result = analyze_data(df)
    print(result)

main()

# This is how production-level analytics scripts are written.