import tkinter as tk

class MethodsView(tk.Frame):
    def __init__(self, master, controller):
        super().__init__(master, bg="#121212")
        self.controller = controller
        self.pack(fill="both", expand=True, padx=20, pady=20)

        self.button_actions = {
            # Álgebra Lineal Numérica
            "Crear tabla de Frecuencia": controller.show_entry,
        }

        # Título principal
        title_label = tk.Label(
            self,
            text="Seleccione un Método",
            font=("Helvetica", 18, "bold"),
            bg="#121212",
            fg="white"
        )
        title_label.pack(pady=(10, 20))

        # Contenedor de columnas
        columns_frame = tk.Frame(self, bg="#121212")
        columns_frame.pack(anchor="center", pady=10)


        # Columnas
        self.create_column(columns_frame,
            "Tabla de Frecuencia",
            [
                "Crear tabla de Frecuencia",
            ]
        ).grid(row=0, column=0, padx=10)


        # Botón Atrás
        back_button = tk.Button(
            self,
            text="Atrás",
            command=controller.show_welcome,
            font=("Helvetica", 14, "bold"),
            bg="#1F1F1F",
            fg="white",
            activebackground="#333333",
            activeforeground="white",
            bd=0,
            padx=20,
            pady=10
        )
        back_button.pack(pady=20)

    def create_column(self, master, title, buttons):
        frame = tk.Frame(master, bg="#121212")

        title_label = tk.Label(
            frame,
            text=title,
            font=("Helvetica", 12, "bold"),
            bg="#121212",
            fg="white",
            wraplength=200,
            justify="center"
        )
        title_label.pack(pady=(0, 10))

        for text in buttons:
            action = self.button_actions.get(text, lambda: print(f"No implementado: {text}"))
            btn = tk.Button(
                frame,
                text=text,
                command=action,
                font=("Helvetica", 10, "bold"),
                bg="#1F1F1F",
                fg="white",
                activebackground="#333333",
                activeforeground="white",
                bd=0,
                padx=10,
                pady=6,
                wraplength=180,
                justify="center"
            )
            btn.pack(pady=4, fill="x")

        return frame
