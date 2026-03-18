from flask import Flask, render_template, request, redirect, session, flash
from models import db, Expense, User
from config import Config







app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)

with app.app_context():
    db.create_all()

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/register', methods=['GET','POST'])
def register():
    if request.method == 'POST':
        user = User(
            username=request.form['username'],
            password=request.form['password']
        )
        db.session.add(user)
        db.session.commit()
        flash("Registered Successfully")
        return redirect('/login')

    return render_template('register.html')

@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        user = User.query.filter_by(
            username=request.form['username'],
            password=request.form['password']
        ).first()

        if user:
            session['user'] = user.username
            return redirect('/dashboard')
        else:
            flash("Invalid credentials")

    return render_template('login.html')

@app.route('/dashboard')
def dashboard():
    if 'user' not in session:
        return redirect('/login')

    expenses = Expense.query.all()
    total = sum(e.amount for e in expenses)
    return render_template('dashboard.html', expenses=expenses, total=total)

@app.route('/add', methods=['GET','POST'])
def add():
    if request.method == 'POST':
        exp = Expense(
            amount=request.form['amount'],
            category=request.form['category'],
            note=request.form['note']
        )
        db.session.add(exp)
        db.session.commit()
        return redirect('/dashboard')

    return render_template('add.html')

@app.route('/delete/<int:id>')
def delete(id):
    exp = Expense.query.get(id)
    db.session.delete(exp)
    db.session.commit()
    return redirect('/dashboard')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    exp = Expense.query.get(id)

    if request.method == 'POST':
        exp.amount = request.form['amount']
        exp.category = request.form['category']
        exp.note = request.form['note']

        db.session.commit()
        return redirect('/dashboard')

    return render_template('edit.html', exp=exp)

@app.route('/admin')
def admin():
    users = User.query.all()
    expenses = Expense.query.all()
    return render_template('admin.html', users=users, expenses=expenses)

@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect('/')

if __name__ == "__main__":
    app.run(debug=True)