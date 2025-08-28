import os

def execute_action(intent):
    action = intent.get("action")
    if action == "open_app":
        os.system('notepad' if os.name == 'nt' else 'open -a TextEdit')
        return "Opening app."
    elif action == "connect_wifi":
        # Placeholder for WiFi handling code
        return "Connecting to WiFi."
    elif action == "write_file":
        with open("output.txt", "w") as f:
            f.write("This is a file written by SmartOS assistant.")
        return "File written successfully."
    else:
        return "Sorry, command not understood."
