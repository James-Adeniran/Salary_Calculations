# Employee Salary Data Analysis

A simple Python project for loading, cleaning, analyzing, and visualizing employee salary data using **Pandas** and **Matplotlib**.

---

## Project Overview

This project demonstrates basic **data analytics workflows in Python**, including:

- Loading data into a DataFrame
- Handling missing values
- Calculating statistical values
- Visualizing salary data with charts

It is beginner-friendly and suitable for learning introductory data analysis concepts.

---

## Features

- Load employee data using Pandas
- Clean missing age and salary values
- Calculate average salary
- Visualize salary distribution using Matplotlib
- Simple and easy-to-understand Python functions

---

## Technologies Used

- Python
- Pandas
- Matplotlib

---

## Project Structure

```bash
project-folder/
│
├── main.py
└── README.md
```

---

## Installation

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd project-folder
```

### 2. Install Required Libraries

```bash
pip install pandas matplotlib
```

---

## How the Code Works

### 1. Load Data

The `load_data()` function creates a dataset containing:

- Employee names
- Ages
- Salaries

Some values are intentionally missing (`None`) to demonstrate data cleaning.

---

### 2. Clean Data

The `clean_data(df)` function:

- Replaces missing age values with the average age
- Replaces missing salary values with the average salary

---

### 3. Calculate Average Salary

The `calculate_average_salary(df)` function calculates the mean salary of all employees.

---

### 4. Plot Salary Distribution

The `plot_salary(df)` function creates a line chart showing employee salaries.

---

## Example Output

### Console Output

```bash
Average Salary is: 63333.333333333336
```

### Salary Distribution Chart

The program displays a line graph representing employee salaries.

---

## Sample Dataset

| Name    | Age | Salary |
|----------|------|---------|
| Alice    | 25   | 50000   |
| Bob      | 30   | 60000   |
| Charlie  | 35   | NaN     |
| David    | NaN  | 80000   |

---

## Learning Objectives

This project helps beginners understand:

- Python functions
- DataFrames in Pandas
- Handling missing data
- Mean calculations
- Basic data visualization
- Simple data analytics workflows

---

## How to Run the Project

```bash
python main.py
```

---

## Future Improvements

Possible enhancements include:

- Reading data from CSV files
- Adding more statistical analysis
- Using bar charts and histograms
- Exporting cleaned data
- Adding user input support
- Improving visualization styling

---

## License

This project is open-source and available for learning and educational purposes.