# Students Performance - ML Project

## Project Overview
This project analyzes student performance data to predict Math Score using Linear Regression built from scratch with NumPy.

We used the StudentsPerformance dataset which contains 1000 students with details like gender, race/ethnicity, parental education, lunch type, test preparation course, and scores in math, reading, and writing.

## Dataset
- **Source:** StudentsPerformance.csv
- **Rows:** 1000 students
- **Columns:** 8 (gender, race_ethnicity, parental_level_of_education, lunch, test_preparation_course, math_score, reading_score, writing_score)

## Tasks Completed

1. **Task 1 - Load Data:** Loaded CSV using Pandas
2. **Task 2 - TMDB API:** Fetched popular movies data from TMDB API and saved as tmdb_movies.csv
3. **Task 3 - Numpy Basics:** Created arrays, reshaping, slicing, and operations
4. **Task 4 - Pandas Basics:** DataFrame operations, filtering, groupby
5. **Task 5 - Understanding Data:** Checked shape, dtypes, missing values, duplicates
6. **Task 6 - Data Cleaning:** Cleaned column names, handled missing values, removed duplicates, saved cleaned_students.csv
7. **Task 7 - Feature Preparation:** Label Encoding, One-Hot Encoding, Train/Test Split (80/20)
8. **Task 8 - Visualization:** Histogram, Boxplots, Correlation Heatmap
9. **Task 9 - ML Model:** Linear Regression from scratch using Gradient Descent
10. **Task 10 - Results:** Saved model_results.csv

## Model Results
- **Model:** Linear Regression (Gradient Descent)
- **Train/Test Split:** 800 / 200
- **Evaluation Metrics:** MSE and R2 Score
- Check `model_results.csv` for final numbers.

## Key Findings
- Reading and Writing scores are highly correlated with Math score.
- Students who completed Test Preparation Course scored higher.
- Parental education level also affects student performance.

## Files in this Project
- `main.ipynb` - Main Jupyter Notebook with all tasks
- `StudentsPerformance.csv` - Original dataset
- `cleaned_students.csv` - Cleaned dataset
- `tmdb_movies.csv` - Movies data from TMDB API
- `model_results.csv` - Final model metrics
- `README.md` - Project documentation

## How to Run
1. Install requirements: `pip install pandas numpy matplotlib seaborn`
2. Open `main.ipynb` in VS Code
3. Run cells from top to bottom (Run All)
4. For Task 2, add your TMDB API Key

## Tools Used
- Python, Pandas, NumPy, Matplotlib, Seaborn, Jupyter Notebook, VS Code