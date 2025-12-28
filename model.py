import pandas as pd
from sklearn.linear_model import LogisticRegression

# Sample training data
data = {
    'cgpa': [6.0, 7.2, 8.5, 9.1, 5.8, 7.8],
    'attendance': [60, 72, 85, 90, 55, 80],
    'skills': [1, 3, 5, 6, 1, 4],
    'internships': [0, 1, 2, 2, 0, 1],
    'placed': [0, 1, 1, 1, 0, 1]
}

df = pd.DataFrame(data)

X = df[['cgpa', 'attendance', 'skills', 'internships']]
y = df['placed']

model = LogisticRegression()
model.fit(X, y)

def predict_placement(cgpa, attendance, skills, internships):
    input_data = pd.DataFrame(
        [[cgpa, attendance, skills, internships]],
        columns=['cgpa', 'attendance', 'skills', 'internships']
    )

    result = model.predict(input_data)
    prob = model.predict_proba(input_data)[0][1]

    return int(result[0]), round(prob * 100, 2)
