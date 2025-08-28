from voice import start_voice_assistant
from fallback_chat import start_chat_gui
import sys

def main():
    if len(sys.argv) > 1 and sys.argv[1] == 'gui':
        start_chat_gui()
    else:
        start_voice_assistant()

if __name__ == '__main__':
    main()
