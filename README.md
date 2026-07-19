 FLASK AUTHENTICATION SYSTEM

 Features

User registration (Sign Up)
User login
Password hashing using Werkzeug
Flask-Login session management
Protected dashboard
Flash messages for user feedback
Flask-Migrate database migrations

Technologies

Python
Flask
Flask-SQLAlchemy
Flask-Login
Flask-Migrate
SQLite
HTML

Project Structure

templates/
sign.html - Sign up page
log.html - Login page
dash.html - Dashboard page - logout link

Python Files
log.py - Routes and authentication logic
logmix.py - Database models and Flask configuration

Other Files
.env → Secret key
migrations/ → Database migration files

Authentication Flow

1. User enters email and password.
2. Password is hashed before saving.
3. Duplicate email is checked.
4. Flash messages notify the user.
5. User logs in using Flask-Login.
6. Dashboard is protected with @login_required.

Error Handling

Duplicate email validation
Invalid login credentials
Database rollback on failure
Flash messages for successful and failed operations

Future Improvements

signin confirmation 
Password reset