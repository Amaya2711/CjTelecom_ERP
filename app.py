from flask import Flask, render_template, request, redirect, url_for, session, flash
from sqlalchemy import create_engine, MetaData, Table, select

app = Flask(__name__)
app.secret_key = 'supersecretkey'

# Cadena de conexión para SQL Server usando pyodbc
db_url = (
    'mssql+pyodbc://SA:AuT1iQS6Gxp9ysX@161.132.37.248/JC_Db?'
    'driver=ODBC+Driver+17+for+SQL+Server&'
    'Persist Security Info=True&Pooling=False&MultipleActiveResultSets=False&Encrypt=no&TrustServerCertificate=no'
)
engine = create_engine(db_url)
metadata = MetaData()
usuario_table = Table('USUARIO', metadata, autoload_with=engine)

@app.route('/', methods=['GET', 'POST'])
def login():
    usuarios = []
    with engine.connect() as conn:
        result = conn.execute(select(usuario_table.c.IdUsuario))
        usuarios = [row[0] for row in result]
    if request.method == 'POST':
        user = request.form['user']
        password = request.form['password']
        stmt = select(usuario_table).where(
            usuario_table.c.IdUsuario == user,
            usuario_table.c.Clave == password,
            usuario_table.c.IdEstado == 1
        )
        with engine.connect() as conn:
            result = conn.execute(stmt).fetchone()
            if result:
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
    session.pop('user', None)
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)
