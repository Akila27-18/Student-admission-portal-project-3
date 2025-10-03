from flask import Flask, render_template, redirect, url_for, flash, request
from forms import RegistrationForm
from utils import send_email, send_sms, EMAIL_CONFIG, mail

app = Flask(__name__)
app.secret_key = 'your_secret_key'

# Flask-Mail setup
app.config.update(
    MAIL_SERVER=EMAIL_CONFIG['MAIL_SERVER'],
    MAIL_PORT=EMAIL_CONFIG['MAIL_PORT'],
    MAIL_USE_TLS=EMAIL_CONFIG['MAIL_USE_TLS'],
    MAIL_USERNAME=EMAIL_CONFIG['MAIL_USERNAME'],
    MAIL_PASSWORD=EMAIL_CONFIG['MAIL_PASSWORD'],
    MAIL_DEBUG=True,
)
mail.init_app(app)

students = []

@app.route('/', methods=['GET', 'POST'])
def home():
    form = RegistrationForm()
    if form.validate_on_submit():
        student = {
            'name': form.name.data,
            'email': form.email.data,
            'phone': form.phone.data,
            'age': form.age.data,
            'course': form.course.data,
            'status': 'Pending'
        }
        students.append(student)

        # Email & SMS notifications
        subject = "Registration Successful"
        body = f"Hello {student['name']},\nYour registration for {student['course']} was successful!"
        send_email(app, student['email'], subject, body)
        send_sms(student['phone'], f"Hi {student['name']}, your registration for {student['course']} was successful!")

        flash(f"Registration successful for {student['name']}! Email & SMS sent.", "success")
        return redirect(url_for('thankyou'))

    return render_template('registration.html', form=form)

@app.route('/thankyou')
def thankyou():
    return render_template('thankyou.html')

# ---------------- Admin Dashboard ----------------
@app.route('/admin', methods=['GET', 'POST'])
def admin():
    search = request.args.get('search', '').lower()
    if search:
        filtered_students = [s for s in students if search in s['name'].lower() 
                             or search in s['email'].lower() 
                             or search in s['course'].lower()]
    else:
        filtered_students = students
    return render_template('admin.html', students=filtered_students, search=search)

@app.route('/admin/approve/<int:index>')
def approve_student(index):
    if 0 <= index < len(students):
        students[index]['status'] = 'Approved'
        flash(f"{students[index]['name']} approved successfully!", "success")
    return redirect(url_for('admin'))

@app.route('/admin/reject/<int:index>')
def reject_student(index):
    if 0 <= index < len(students):
        students[index]['status'] = 'Rejected'
        flash(f"{students[index]['name']} rejected.", "danger")
    return redirect(url_for('admin'))

if __name__ == '__main__':
    app.run(debug=True)
