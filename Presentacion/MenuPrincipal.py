import tkinter as tk


class MenuPrincipal(tk.Toplevel):
    def __init__(self, master=None, idcargo=None):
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
        # Forzar que todos los botones estén activos
        self.botones_refs = []
        for nombre in botones:
            btn = tk.Button(self, text=nombre, width=20, state=tk.NORMAL)
            btn.pack(padx=10, pady=5)
            btn.bind('<FocusIn>', lambda e, b=btn: b.config(bg='#d0e0ff'))
            btn.bind('<FocusOut>', lambda e, b=btn: b.config(bg='SystemButtonFace'))
            btn.bind('<Return>', lambda e, b=btn: b.invoke())
            self.botones_refs.append(btn)
        # Dar foco al primer botón
        if self.botones_refs:
            self.botones_refs[0].focus_set()

if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()
    menu = MenuPrincipal(root)
    menu.mainloop()
