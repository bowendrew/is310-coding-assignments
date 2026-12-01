# Exploring and Visualizing U.S. Governors

## Project Overview

This project uses Pandas and Altair to explore historical data about U.S. governors. The goal is to better understand the dataset's structure and contents while identifying patterns in the ages and educational backgrounds of governors over time.

## Research Question

How have the ages and educational backgrounds of U.S. governors changed over time?

## Dataset

The dataset comes from [A Historical Dataset of U.S. Governors](https://www.responsible-datasets-in-context.com/posts/gubernatorial-bios/index.html) from Responsible Datasets in Context.

The dataset contains 2,486 records and 20 columns, with governors first entering office between 1775 and 2025. It includes information about governors' ages, educational backgrounds, political affiliations, military service, and other biographical characteristics.

## Data Exploration

I the following methods to learn more about the dataset:

- `head()` to preview the dataset.
- `shape` to identify the number of rows and columns.
- `info()` to examine column names and data types.
- `describe()` to generate descriptive statistics.
- `isna().sum()` to identify missing values.
- `value_counts()` to examine college attendance.

## Visualizations

I created two interactive visualizations using Altair:

1. **Age and College Attendance of U.S. Governors Over Time:** A scatterplot displaying governors' starting ages and first years in office, with colors representing recorded college attendance.
2. **Recorded College Attendance of U.S. Governors by Decade:** A line chart displaying the percentage of governors with recorded college attendance by decade.

## Key Findings

- The average age of governors when first entering office was approximately 49.73 years old.
- Approximately 68.34% of governors had recorded college attendance.
- Governors in more recent years appear to be slightly older when first entering office.
- Recorded college attendance increased substantially throughout the twentieth century.

One limitation of the dataset is that historical biographies may not contain complete educational information. Therefore, a lack of recorded college attendance does not necessarily mean that a governor did not attend college.

## How to Run

1. Clone or download the repository.
2. Open the `pandas-eda` folder in VS Code.
3. Create or activate a Python virtual environment.
4. Install the required libraries using `pip install pandas "altair[all]" ipykernel`.
5. Open `USGovernorsEDA.ipynb`.
6. Select the appropriate Python kernel.
7. Run all notebook cells.

## AI Use Disclosure

I used ChatGPT to support the overall process throughout this project, mainly using it to summarize the overall report and improve existing code/visualizations. I ran and reviewed the code outputs/visualizations alongside the help of AI as well.