from flask import Flask, render_template
import pandas as pd

app = Flask(__name__)

# Load the dataset
try:
    data = pd.read_csv('data/data_science_salaries.csv')
    print("✅ Data loaded successfully!")
except Exception as e:
    print(f"❌ Error loading data: {e}")
    data = None

@app.route('/')
def index():
    try:
        avg_salary = data['salary_in_usd'].mean()
        max_salary = data['salary_in_usd'].max()
        min_salary = data['salary_in_usd'].min()
        salary_counts = data['salary_in_usd'].value_counts().to_dict()
        labels = list(salary_counts.keys())
        values = list(salary_counts.values())
        return render_template(
            'index.html',
            avg_salary=round(avg_salary, 2),
            max_salary=max_salary,
            min_salary=min_salary,
            labels=labels,
            values=values
        )
    except Exception as e:
        print(f"Error in index route: {e}")
        return "Error loading data"


@app.route('/analysis')
def analysis():
    if data is None:
        return "Error: Dataset not available."

    try:
        # Get top 10 job titles by frequency
        top_jobs = data['job_title'].value_counts().head(10).to_dict()
        job_titles = list(top_jobs.keys())
        job_counts = list(top_jobs.values())

        print("✅ Analysis page data loaded successfully!")
        return render_template(
            'analysis.html',
            job_titles=job_titles,
            job_counts=job_counts
        )
    except Exception as e:
        print(f"❌ Error in analysis route: {e}")
        return "Error processing analysis page data."

if __name__ == '__main__':
    app.run(debug=True)
