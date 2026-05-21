from flask import Flask, render_template, redirect, url_for, session, flash, request
from flask_mysqldb import MySQL
app = Flask(__name__)
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = '142513'
app.config['MYSQL_DB'] = 'spendsense_ai'
app.config['MYSQL_PORT'] = 3307
mysql = MySQL(app)
app.secret_key = 'spendsense-ai-secret-key'

# ─────────────────────────────────────────
# PUBLIC ROUTES
# ─────────────────────────────────────────

@app.route('/')
def home():
    return render_template('index.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        # TODO: validate credentials against MySQL
        # email    = request.form['email']
        # password = request.form['password']
        flash('Login functionality coming soon!', 'error')
        return redirect(url_for('login'))
    return render_template('login.html')


@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        # TODO: create user in MySQL, hash password
        # name     = request.form['name']
        # email    = request.form['email']
        # password = request.form['password']
        flash('Account created! Please log in.', 'success')
        return redirect(url_for('login'))
    return render_template('signup.html')


@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('home'))


# ─────────────────────────────────────────
# PROTECTED ROUTES (require login)
# ─────────────────────────────────────────

def login_required(f):
    """Simple decorator — replace with flask_login later."""
    from functools import wraps
    @wraps(f)
    def decorated(*args, **kwargs):
        if 'user_id' not in session:
            flash('Please log in first.', 'error')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated


@app.route('/dashboard')
@login_required
def dashboard():
    # TODO: pull real data from MySQL + run ML predictions
    return render_template('dashboard.html',
        total_this_month = 0,
        month_change     = '+0%',
        total_saved      = 0,
        health_score     = None,
        health_label     = 'Not enough data yet',
        top_category     = None,
        trend_labels     = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'],
        trend_data       = [0, 0, 0, 0, 0, 0],
        pie_labels       = [],
        pie_data         = [],
        recent_expenses  = [],
        ai_insight       = 'Log at least 5 expenses to unlock your first AI insight!',
    )


@app.route('/expenses')
@login_required
def expenses():
    # TODO: fetch all expenses for current user
    return render_template('expenses.html')


@app.route('/expenses/add', methods=['POST'])
@login_required
def add_expense():
    # TODO: insert into MySQL
    flash('Expense added!', 'success')
    return redirect(url_for('dashboard'))


@app.route('/expenses/edit/<int:id>')
@login_required
def edit_expense(id):
    # TODO: fetch expense by id, render edit form
    return redirect(url_for('expenses'))


@app.route('/expenses/delete/<int:id>')
@login_required
def delete_expense(id):
    # TODO: delete from MySQL
    flash('Expense deleted.', 'success')
    return redirect(url_for('expenses'))


@app.route('/budgets')
@login_required
def budgets():
    # TODO: fetch budget data
    return render_template('budgets.html')


@app.route('/insights')
@login_required
def insights():
    # TODO: run scikit-learn models, return predictions
    return render_template('insights.html')


@app.route('/reports')
@login_required
def reports():
    # TODO: generate monthly reports with pandas
    return render_template('reports.html')


# ─────────────────────────────────────────
@app.route('/test_db')
def test_db():
    cur = mysql.connection.cursor()
    cur.execute("SELECT 1")
    cur.close()
    return "Database connected successfully!"
if __name__ == '__main__':
    app.run(debug=True)