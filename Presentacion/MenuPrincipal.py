import tkinter as tk

class MenuPrincipal(tk.Toplevel):
    def __init__(self, master=None):
        super().__init__(master)
        self.title('Menú Principal ERP')
        self.geometry('350x400')
        label = tk.Label(self, text='Bienvenido al ERP', font=('Arial', 16))
        label.pack(padx=20, pady=20)
        botones = [
            'Operaciones',
            'Pagos',
            'Logistica',
            'Administracion',
            'Mantenimiento',
            'Planta',
            'Legal'
        ]
        for nombre in botones:
            btn = tk.Button(self, text=nombre, width=20)
            btn.pack(padx=10, pady=5)

if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()
    menu = MenuPrincipal(root)
    menu.mainloop()
