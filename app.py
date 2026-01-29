from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    email = db.Column(db.String(100))
    age = db.Column(db.Integer)


# ✅ RUTA PRINCIPAL (como el ejemplo del profe)
@app.route('/')
def home():
    users = User.query.all()
    return render_template('show_data.html', users=users)


@app.route('/create_user', methods=['GET','POST'])
def start():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        age = request.form['age']

        new_user = User(name=name, email=email, age=age)
        db.session.add(new_user)
        db.session.commit()
        return redirect('/')

    return render_template('create_user.html')


@app.route('/create_user_other_way')
def create_user_other_way():
    return render_template('create_user.html')


@app.route('/edit_user/<int:id>', methods=['GET','POST'])
def edit_user(id):
    user = User.query.get(id)

    if request.method == 'POST':
        user.name = request.form['name']
        user.email = request.form['email']
        user.age = request.form['age']
        db.session.commit()
        return redirect('/')

    return render_template('edit_user.html', user=user)


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
