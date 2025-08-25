
from flask import Flask, render_template, request, redirect, url_for, session, flash

from flask_login import LoginManager, UserMixin, login_user, logout_user, current_user
from flask_sqlalchemy import SQLAlchemy
from Presentacion.models import db, Usuario
from Presentacion.fmrMulta import fmr_multa
from Presentacion.api import bp_api

app = Flask(__name__)
app.secret_key = 'supersecretkey'
app.config['UPLOAD_FOLDER'] = 'uploads/legal_docs'
app.config['SQLALCHEMY_DATABASE_URI'] = (
    'mssql+pyodbc://SA:AuT1iQS6Gxp9ysX@161.132.37.248/JC_Db?'
    'driver=ODBC+Driver+17+for+SQL+Server&'
    'Persist Security Info=True&Pooling=False&MultipleActiveResultSets=False&Encrypt=no&TrustServerCertificate=no'
)
app.config['SQLALCHEMY_ENGINE_OPTIONS'] = {
    'pool_pre_ping': True
}
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False


# Inicializar SQLAlchemy con la app
db.init_app(app)
app.register_blueprint(fmr_multa)
app.register_blueprint(bp_api)

# Inicializar Flask-Login
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

# user_loader para Flask-Login
@login_manager.user_loader
def load_user(user_id):
    return Usuario.query.get(user_id)




@app.route('/', methods=['GET', 'POST'])
def login():
    usuarios = [u.IdUsuario for u in Usuario.query.all()]
    if request.method == 'POST':
        user = request.form['user']
        password = request.form['password']
        usuario = Usuario.query.filter_by(IdUsuario=user, Clave=password, IdEstado=1).first()
        if usuario:
            login_user(usuario)
            session['user'] = user
            return redirect(url_for('menu_principal'))
        else:
            flash('Usuario no Existe', 'danger')
    return render_template('login.html', usuarios=usuarios)

@app.route('/menu')
def menu_principal():
    if 'user' not in session:
        return redirect(url_for('login'))
    return render_template('menu.html', user=session['user'])

@app.route('/logout')
def logout():
    logout_user()
    session.pop('user', None)
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)
