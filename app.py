from MySQLdb.cursors import DictCursor
from flask import Flask, render_template, request
from flask_mysqldb import MySQL
from model import predict_placement

app = Flask(__name__)

# MySQL Configuration
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'Sneha@123'
app.config['MYSQL_DB'] = 'student_placement'

mysql = MySQL(app)

# Home Page
@app.route('/')
def home():
    return render_template('index.html')

# Prediction + Store in DB
@app.route('/predict', methods=['POST'])
def predict():
    name = request.form['name']
    cgpa = float(request.form['cgpa'])
    attendance = float(request.form['attendance'])
    skills = int(request.form['skills'])
    internships = int(request.form['internships'])

    result, probability = predict_placement(
        cgpa, attendance, skills, internships
    )

    status = "Placed" if result == 1 else "Not Placed"

    cur = mysql.connection.cursor()
    cur.execute(
        "INSERT INTO students (name,cgpa, attendance, skills, internships, result, probability) "
        "VALUES (%s,%s, %s, %s, %s, %s, %s)",
        ( name,cgpa, attendance, skills, internships, status, probability)
    )
    mysql.connection.commit()
    cur.close()

    return render_template(
        'result.html',
        status=status,
        probability=probability
    )

# Dashboard
@app.route('/dashboard')
def dashboard():
    cur = mysql.connection.cursor(DictCursor)

    cur.execute("SELECT * FROM students")
    students = cur.fetchall()
    cur.close()
    return render_template('dashboard.html', students=students)

if __name__ == "__main__":
    app.run(debug=True)
