import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

class EntryTable(tk.Frame):  # Heredar de tk.Frame
    def __init__(self, master, controller):
        super().__init__(master, bg="#121212")  # Aquí solo pasamos master y bg
        self.controller = controller
        self.pack(fill="both", expand=True, padx=20, pady=20)

        tk.Label(self, text="Tabla de Frecuencia", font=("Helvetica", 16, "bold"),
                 bg="#121212", fg="white").pack(pady=10)

        # Entrada para las variables
        tk.Label(self, text="Variable Menor:", bg="#121212", fg="white").pack()
        self.entry_var_min = tk.Entry(self, width=40)
        self.entry_var_min.insert(0, "20")
        self.entry_var_min.pack(pady=5)

        tk.Label(self, text="Variable Mayor:", bg="#121212", fg="white").pack()
        self.entry_var_max = tk.Entry(self, width=30)
        self.entry_var_max.insert(0, "90")
        self.entry_var_max.pack(pady=5)

        tk.Label(self, text="Amplitud:", bg="#121212", fg="white").pack()
        self.entry_amp = tk.Entry(self, width=30)
        self.entry_amp.insert(0, "10")
        self.entry_amp.pack(pady=5)

        tk.Label(self, text="Frecuencia Absoluta:", bg="#121212", fg="white").pack()
        self.entry_frec = tk.Entry(self, width=30)
        self.entry_frec.insert(0, "20, 35, 50, 49, 25, 15, 6")
        self.entry_frec.pack(pady=5)

        tk.Button(self, text="Calcular", command=self.calculate,
                  font=("Helvetica", 12), bg="#1F1F1F", fg="white",
                  activebackground="#333333", activeforeground="white", bd=0, padx=15, pady=5).pack(pady=10)

        tk.Button(self, text="Atrás", command=self.controller.show_methods,
                  font=("Helvetica", 12, "bold"), bg="#1F1F1F", fg="white",
                  activebackground="#333333", activeforeground="white", bd=0, padx=20, pady=10).pack(pady=10)

    def calculate(self):
        try:
            # Obtenemos los valores de las entradas
            var_min = float(self.entry_var_min.get())
            var_max = float(self.entry_var_max.get())
            amp = float(self.entry_amp.get())
            frec_str = self.entry_frec.get()

            # Convertir las frecuencias a una lista de enteros
            frec = list(map(int, frec_str.split(',')))

            if len(frec) == 0:
                raise ValueError("La lista de frecuencias no puede estar vacía.")

            # Validar que el número de frecuencias coincida con el número de intervalos
            num_intervals = int((var_max - var_min) / amp)
            if len(frec) != num_intervals:
                raise ValueError(f"El número de frecuencias debe ser igual al número de intervalos ({num_intervals}).")

            # Llamar a la función para mostrar la tabla
            self.show_table(var_min, var_max, amp, frec)
        except ValueError as e:
            messagebox.showerror("Error", f"Hubo un error en los datos ingresados: {str(e)}")

    def show_table(self, var_min, var_max, amp, frec):
        popup = tk.Toplevel(self)
        popup.title("Tabla de Frecuencia")
        popup.geometry("700x400")
        popup.configure(bg="#121212")

        # Crear el Treeview para mostrar la tabla
        tree = ttk.Treeview(popup, columns=("Intervalo", "Frecuencia Absoluta", "Frecuencia Relativa", "Frecuencia Acumulada"),
                            show="headings", style="Custom.Treeview")
        tree.pack(fill="both", expand=True, padx=10, pady=10)

        # Estilo personalizado
        style = ttk.Style()
        style.configure("Custom.Treeview", background="#121212", foreground="white", fieldbackground="#121212")
        style.configure("Custom.Treeview.Heading", background="#333333", foreground="white")
        
        # Definir las columnas
        tree.heading("Intervalo", text="Intervalo")
        tree.heading("Frecuencia Absoluta", text="Frecuencia Absoluta")
        tree.heading("Frecuencia Relativa", text="Frecuencia Relativa")
        tree.heading("Frecuencia Acumulada", text="Frecuencia Acumulada")

        # Calcular los intervalos
        intervals = []
        lower = var_min
        while lower < var_max:
            upper = lower + amp
            intervals.append(f"{lower}-{upper}")
            lower = upper

        # Calcular la frecuencia relativa y la acumulada
        total_frec = sum(frec)
        acum_frec = 0
        for i, interval in enumerate(intervals):
            rel_frec = frec[i] / total_frec
            acum_frec += frec[i]
            tree.insert("", "end", values=(interval, frec[i], f"{rel_frec:.4f}", acum_frec))

        # Mostrar la ventana emergente
        popup.mainloop()
