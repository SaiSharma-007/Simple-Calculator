import tkinter as tk
from tkinter import ttk
from .core import Calculator

class CalculatorGUI:
    def __init__(self, master):
        self.master = master
        master.title("Calculator")
        master.geometry("300x400")

        self.calc = Calculator()

        self.display_var = tk.StringVar()
        self.display_var.set("0")

        # Display area
        self.display = tk.Entry(master, textvariable=self.display_var, font=('Arial', 20), justify='right', state='readonly')
        self.display.grid(row=0, column=0, columnspan=4, sticky="nsew", padx=5, pady=5)

        self.current_input = ""
        self.is_result_shown = False

        self.create_buttons()
        self.bind_keys()

        # Configure grid expansion
        for i in range(1, 6):
            master.grid_rowconfigure(i, weight=1)
        for i in range(4):
            master.grid_columnconfigure(i, weight=1)

    def create_buttons(self):
        buttons = [
            ('C', 1, 0), ('DEL', 1, 1), ('M+', 1, 2), ('M-', 1, 3),
            ('7', 2, 0), ('8', 2, 1), ('9', 2, 2), ('/', 2, 3),
            ('4', 3, 0), ('5', 3, 1), ('6', 3, 2), ('*', 3, 3),
            ('1', 4, 0), ('2', 4, 1), ('3', 4, 2), ('-', 4, 3),
            ('0', 5, 0), ('.', 5, 1), ('=', 5, 2), ('+', 5, 3),
            ('MR', 6, 0, 4)
        ]

        for btn in buttons:
            text = btn[0]
            row = btn[1]
            col = btn[2]
            colspan = btn[3] if len(btn) > 3 else 1

            action = lambda x=text: self.on_button_click(x)
            b = ttk.Button(self.master, text=text, command=action)
            b.grid(row=row, column=col, columnspan=colspan, sticky="nsew", padx=2, pady=2)

    def on_button_click(self, char):
        if char == 'C':
            self.clear()
        elif char == 'DEL':
            self.backspace()
        elif char == '=':
            self.calculate()
        elif char == 'M+':
            if self.is_result_shown or self.current_input:
                try:
                    val = float(self.current_input) if self.current_input else float(self.display_var.get())
                    self.calc.memory_add(val)
                except ValueError:
                    pass
        elif char == 'M-':
            if self.is_result_shown or self.current_input:
                try:
                    val = float(self.current_input) if self.current_input else float(self.display_var.get())
                    self.calc.memory_subtract(val)
                except ValueError:
                    pass
        elif char == 'MR':
            val = self.calc.memory_recall()
            self.current_input = str(val)
            self.display_var.set(self.current_input)
            self.is_result_shown = False
        else:
            self.append_char(char)

    def clear(self):
        self.current_input = ""
        self.display_var.set("0")
        self.is_result_shown = False

    def backspace(self):
        if self.is_result_shown:
            self.clear()
            return

        if "Error" in self.display_var.get():
            self.clear()
            return

        if self.current_input:
            self.current_input = self.current_input[:-1]
            if not self.current_input:
                self.display_var.set("0")
            else:
                self.display_var.set(self.current_input)

    def append_char(self, char):
        if self.is_result_shown:
            if char in ['+', '-', '*', '/']:
                self.is_result_shown = False
            else:
                self.current_input = ""
                self.is_result_shown = False

        if "Error" in self.display_var.get():
            self.clear()

        self.current_input += char
        self.display_var.set(self.current_input)

    def calculate(self):
        if not self.current_input:
            return

        result = self.calc.evaluate(self.current_input)
        self.display_var.set(str(result))
        self.current_input = str(result) if not isinstance(result, str) or not result.startswith("Error") else ""
        self.is_result_shown = True

    def bind_keys(self):
        self.master.bind('<Return>', lambda e: self.calculate())
        self.master.bind('<KP_Enter>', lambda e: self.calculate())
        self.master.bind('<BackSpace>', lambda e: self.backspace())
        self.master.bind('<Escape>', lambda e: self.clear())

        for key in ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '.', '+', '-', '*', '/']:
            self.master.bind(key, lambda e, char=key: self.append_char(char))

def main():
    root = tk.Tk()
    app = CalculatorGUI(root)
    root.mainloop()

if __name__ == '__main__':
    main()
