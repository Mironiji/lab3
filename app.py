from flask import Flask, request, render_template, session
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
import secrets
import datetime
from User import User

app = Flask(__name__)
app.secret_key = secrets.token_hex()
app.permanent_session_lifetime = datetime.timedelta(days=365)

login_manager = LoginManager(app)

# словарь в качестве БД в рамках данной лабы
admin = User(1)
admin.set_password('qwerty').set_name('Miron')
users = {'user': admin}

@login_manager.user_loader
def load_user(user_id):
    for user in users:
        if users[user].get_id() == user_id:
            return users[user]
    return None

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if username in users.keys():
            if users[username].check_password(password):
                login_user(users[username], remember=True if request.form['radioRememberMe'] == 'rememberMe' else False)
                return render_template('secret_page.html', username=current_user.name, visits=session.get('visits', None), auth=True)
            else:
                return render_template('index.html', auth=current_user.is_authenticated, exception='incorrect password')
        else:
            return render_template('index.html', auth=current_user.is_authenticated, exception='unknown user')

    return render_template('index.html', auth=current_user.is_authenticated)

@app.route('/secret_page')
def secret_page():
    if current_user.is_authenticated:
        return render_template('secret_page.html', username=current_user.name, visits=session.get('visits', None), auth=True)
    else:
        return render_template('index.html', auth=False)

@app.route('/visits_couter_page')
def visits_counter_page():
    if 'visits' in session:
        session['visits'] += 1
    else:
        session['visits'] = 1
    return render_template('visits_counter_page.html', visits=session.get('visits', None), auth=current_user.is_authenticated)

@app.route('/close_session_page')
def close_session_page():
    logout_user()
    session.clear()
    return render_template('close_session_page.html', auth=False)

if __name__ == "__main__":
    app.run(debug=True)