from flask_sqlalchemy import SQLAlchemy
from flask import Flask
from flask_login import LoginManager, UserMixin
from flask_migrate import Migrate
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///logm.db'
db = SQLAlchemy(app)
migrate = Migrate(app, db)

class Logg(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key = True)
    email = db.Column(db.String(200), unique = True, nullable = False)
    password = db.Column(db.String(200), nullable = False)

    login_manager = LoginManager()
    login_manager.init_app(app)
    @login_manager.user_loader
    def user(user_id):
        return Logg.query.get(int(user_id))
    