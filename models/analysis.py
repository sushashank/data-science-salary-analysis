from flask import Flask, render_template
import pandas as pd

app = Flask(__name__)

# Load the dataset
data = pd.read_csv('./data/data_science_salaries.csv')

@app.route('/')
def index():
    # Calculate some basic stats
    avg_salary = data['salary_in_usd'].mean()
    max_salary = data['salary_in_usd'].max()
    min_salary = data['salary_in_usd'].min()
    # Prepare data for chart (salary distribution)
    salary_counts = data['salary_in_usd'].value_counts().to_dict()
    labels = list(salary_counts.keys())
    values = list(salary_counts.values())
    return render_template('index.html', avg_salary=round(avg_salary, 2), max_salary=max_salary, min_salary=min_salary, labels=labels, values=values)

# Additional route for a detailed analysis page
@app.route('/analysis')
def analysis():
    top_jobs = data['job_title'].value_counts().head(10).to_dict()
    job_titles = list(top_jobs.keys())
    job_counts = list(top_jobs.values())
    return render_template('analysis.html', job_titles=job_titles, job_counts=job_counts)

if __name__ == '__main__':
    app.run(debug=True)
