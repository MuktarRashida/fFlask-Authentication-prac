from logmix import db, app, Logg
from flask import request, render_template, flash,redirect
from flask_login import login_user, logout_user, current_user, login_required
from werkzeug.security import generate_password_hash, check_password_hash


@app.route('/signin', methods = ['GET', 'POST'])
def signin():
    print (1)
    with app.app_context():
        print(2)
        if request.method == 'POST':
            print(3)
            email = request.form.get('email')
            print(4)
            password = request.form.get('password')
            hashed = generate_password_hash(password)
            print(5)
            new = Logg(email = email, password = hashed)
            user = Logg.query.filter_by(email = email).first()
            try:
                if user:
                    flash('email already exists')
                    return redirect('/login')
                else:
                    db.session.add(new)
                    db.session.commit()
            except:
                db.session.rollback()
                flash('sucessfully signed in')
            return redirect('/login')
        return render_template('sign.html')
    
@app.route('/login', methods = ['GET', 'POST'])
def login():
    with app.app_context():
        if request.method == 'POST':
            email = request.form.get('email')
            password = request.form.get('password')
            user = Logg.query.filter_by(email = email).first()
            if user and check_password_hash(user.password, password):
                login_user(user)
                flash('login sucessful')
                return redirect('/dashboard')
            else:
                flash('invalid email or password')
        return render_template('log.html')
    
@app.route('/dashboard')
@login_required
def dashboard():
    message = f'welcome {current_user.email}'
    return render_template('dash.html',message=message)


@app.route('/logut')
def logut():
    logout_user()
    return redirect('/login')





if __name__ == '__main__':
    app.run(debug = True)
        