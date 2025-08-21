import tkinter as tk
from views.welcome_view import WelcomeView
from views.methods_view import MethodsView
from views.table_entry_view import EntryTable
from models.calculate_cuartil import calculate_cuartil
class AppController:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Aplicación de Métodos Numéricos")
        self.root.configure(bg="#1e1e1e")
        self.root.geometry("800x600")
        self.current_view = None
        self.popups = []

    def run(self):
        self.show_welcome()
        self.root.mainloop()

    def show_welcome(self):
        self.clear_view()
        self.current_view = WelcomeView(self.root, self)

    def show_methods(self):
        self.clear_view()
        self.close_all_popups()
        self.current_view = MethodsView(self.root, self)

    def clear_view(self):
        if self.current_view is not None:
            self.current_view.destroy()

    def show_popup(self, title, message, width=80, height=25):
        popup = tk.Toplevel(self.root)
        popup.title(title)
        popup.configure(bg="#121212")

        text_widget = tk.Text(popup, wrap="word", bg="#1E1E1E", fg="white",
                            font=("Consolas", 10), width=width, height=height)
        text_widget.insert("1.0", message)
        text_widget.config(state="disabled")
        text_widget.pack(padx=10, pady=10)

        self.popups.append(popup)  # Guardar la referencia

    def close_all_popups(self):
        for popup in self.popups:
            try:
                popup.destroy()
            except:
                pass
        self.popups.clear()

    #dfjlkgdflg
    
    def show_entry(self):
        self.clear_view()
        self.current_view = EntryTable(self.root, self)
    
    def solve_cuartiles(self, min, max, amp, frec):
        return calculate_cuartil(min, max, amp, frec)

    
    


