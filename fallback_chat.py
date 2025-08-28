import tkinter as tk
from nlu import parse_command
from automation import execute_action

def start_chat_gui():
    root = tk.Tk()
    root.title("SmartOS Chat Assistant")

    def send_command():
        user_input = entry.get()
        intent = parse_command(user_input)
        response = execute_action(intent)
        result_label.config(text=response)

    entry = tk.Entry(root, width=50)
    entry.pack()
    send_btn = tk.Button(root, text="Send", command=send_command)
    send_btn.pack()
    result_label = tk.Label(root, text="")
    result_label.pack()
    root.mainloop()
