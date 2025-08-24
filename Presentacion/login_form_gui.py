
import tkinter as tk
from tkinter import messagebox
from sqlalchemy import create_engine, MetaData, Table, select
from MenuPrincipal import MenuPrincipal

# Cadena de conexión para SQL Server usando pyodbc
db_url = (
    'mssql+pyodbc://SA:AuT1iQS6Gxp9ysX@161.132.37.248/JC_Db?'
    'driver=ODBC+Driver+17+for+SQL+Server&'
    'Persist Security Info=True&Pooling=False&MultipleActiveResultSets=False&Encrypt=no&TrustServerCertificate=no'
)

def validar_usuario(user, password):
    engine = create_engine(db_url)
    metadata = MetaData()
    usuario_table = Table('USUARIO', metadata, autoload_with=engine)
    stmt = select(usuario_table).where(
        usuario_table.c.IDUSUARIO == user,
        usuario_table.c.CLAVE == password,
        usuario_table.c.IDESTADO == 1
    )
    with engine.connect() as conn:
        result = conn.execute(stmt).fetchone()
        if result:
            # Retornar el registro completo para obtener IDCARGO
            return dict(result)
        else:
            return None

def login():
    user = entry_user.get()
    password = entry_pass.get()
    user_data = validar_usuario(user, password)
    if user_data:
        root.withdraw()
        mostrar_menu_principal(user_data)
    else:
        entry_user.delete(0, tk.END)
        entry_pass.delete(0, tk.END)
        entry_user.focus_set()
        messagebox.showerror('Acceso', 'Usuario no Existe')

def mostrar_menu_principal(user_data):
    idcargo = user_data.get('IDCARGO', None)
    menu = MenuPrincipal(root, idcargo)

root = tk.Tk()
root.title('Login')

label_user = tk.Label(root, text='IDUSUARIO:')
label_user.grid(row=0, column=0, padx=10, pady=10)
entry_user = tk.Entry(root)
entry_user.grid(row=0, column=1, padx=10, pady=10)

label_pass = tk.Label(root, text='CLAVE:')
label_pass.grid(row=1, column=0, padx=10, pady=10)
entry_pass = tk.Entry(root, show='*')
entry_pass.grid(row=1, column=1, padx=10, pady=10)

btn_login = tk.Button(root, text='Ingresar', command=login)
btn_login.grid(row=2, column=0, columnspan=2, pady=10)

root.mainloop()
