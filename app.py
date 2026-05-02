import os
from flask import Flask, render_template, request, redirect, url_for, flash
from datetime import datetime

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'azure-student-secret-key-2024')

# In-memory student database (for demo; Azure SQL can be integrated)
students = []
student_id_counter = 1

@app.route('/')
def index():
    """Home - Student list with stats."""
    return render_template('index.html', students=students, total=len(students))

@app.route('/add', methods=['POST'])
def add_student():
    """Add a new student."""
    global student_id_counter
    name = request.form.get('name', '').strip()
    email = request.form.get('email', '').strip()
    course = request.form.get('course', '').strip()
    year = request.form.get('year', '1')
    grade = request.form.get('grade', 'A')
    
    if not name or not email:
        flash('Name and Email are required!', 'error')
        return redirect(url_for('index'))
    
    # Check duplicate email
    if any(s['email'] == email for s in students):
        flash('Email already exists!', 'error')
        return redirect(url_for('index'))
    
    student = {
        'id': student_id_counter,
        'name': name,
        'email': email,
        'course': course,
        'year': year,
        'grade': grade,
        'joined': datetime.now()
    }
    students.append(student)
    student_id_counter += 1
    flash(f'Student {name} added successfully!', 'success')
    return redirect(url_for('index'))

@app.route('/delete/<int:student_id>')
def delete_student(student_id):
    """Delete a student."""
    global students
    students = [s for s in students if s['id'] != student_id]
    flash('Student deleted!', 'success')
    return redirect(url_for('index'))

@app.route('/search')
def search_students():
    """Search students by name or course."""
    query = request.args.get('q', '').strip().lower()
    if query:
        results = [s for s in students if query in s['name'].lower() or query in s['course'].lower()]
    else:
        results = students
    return render_template('search.html', students=results, query=query)

@app.route('/stats')
def stats():
    """Statistics dashboard."""
    total = len(students)
    year_counts = {}
    grade_counts = {}
    course_counts = {}
    
    for s in students:
        year_counts[s['year']] = year_counts.get(s['year'], 0) + 1
        grade_counts[s['grade']] = grade_counts.get(s['grade'], 0) + 1
        course_counts[s['course']] = course_counts.get(s['course'], 0) + 1
    
    return render_template('stats.html', total=total, year_counts=year_counts, 
                     grade_counts=grade_counts, course_counts=course_counts)

@app.route('/about')
def about():
    """About Azure."""
    return render_template('about.html')

@app.route('/health')
def health():
    """Health check for Azure."""
    return {'status': 'healthy', 'app': 'Azure Student System', 'timestamp': datetime.now().isoformat()}, 200

if __name__ == '__main__':
    port = int(os.environ.get('WEBSITES_PORT', 8000))
    app.run(host='0.0.0.0', port=port)
