import tkinter as tk
from password_analyser import PasswordAnalyser

class passwordAnalyserGUI:
    """GUI application"""
    def __init__(self, root):
        self.root = root
        self.root.title("Password Analyser")

        tk.Label(root, text="enter password").pack()
        self.password_entry = tk.Entry(root, show="*")
        self.password_entry.pack()
        
        self.show_password = tk.BooleanVar()
        tk.Checkbutton(root, text="Show password", variable=self.show_password, command=self.toggle_password_visibility).pack()
        
        analyse_button = tk.Button(root, text="Analyse password", width=25, command=self.analyse_button_clicked)
        analyse_button.pack()

        clear_button = tk.Button(root, text="Clear", width=25, command=self.clear_button_clicked)
        clear_button.pack()

        self.results_text = tk.Text(root, height=20, width=60)
        self.results_text.pack(pady=10)
        self.results_text.tag_config("strong", foreground="green", font=("Arial", 10, "bold"))
        self.results_text.tag_config("moderate", foreground="orange", font=("Arial", 10, "bold"))
        self.results_text.tag_config("weak", foreground="red", font=("Arial", 10, "bold"))
    
    def analyse_button_clicked(self):
        password = self.password_entry.get()
        analyser = PasswordAnalyser()
        result = analyser.analyse(password)
        self.results_text.delete('1.0', tk.END)
        self.results_text.insert('1.0', result)

        if "STRONG PASSWORD" in result:
            start_pos = self.results_text.search("STRONG PASSWORD", "1.0", tk.END)
            if start_pos:
                end_pos = f"{start_pos}+{len("STRONG PASSWORD")}c"
                self.results_text.tag_add("strong", start_pos, end_pos)
        
        if "MODERATE PASSWORD" in result:
            start_pos = self.results_text.search("MODERATE PASSWORD", "1.0", tk.END)
            if start_pos:
                end_pos = f"{start_pos}+{len("MODERATE PASSWORD")}c"
                self.results_text.tag_add("moderate", start_pos, end_pos)
        
        if "WEAK PASSWORD" in result:
            start_pos = self.results_text.search("WEAK PASSWORD", "1.0", tk.END)
            if start_pos:
                end_pos = f"{start_pos}+{len("WEAK PASSWORD")}c"
                self.results_text.tag_add("weak", start_pos, end_pos)
    
    def clear_button_clicked(self):
        self.password_entry.delete(0, tk.END)
        self.results_text.delete('1.0', tk.END)

    def toggle_password_visibility(self):
        if self.show_password.get():
            self.password_entry.config(show="")
        else:
            self.password_entry.config(show="*")

if __name__ == "__main__":
    root = tk.Tk()
    app = passwordAnalyserGUI(root)
    root.mainloop()