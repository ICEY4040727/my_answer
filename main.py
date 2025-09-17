import argparse
import tkinter as tk
from gui import ChatGUI
#from cli_chatbot import CLIChatBot

def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument("--cli", action="store_true", help="使用命令行模式")
    return parser.parse_args()

def main():
    args = parse_args()
    if args.cli:
        bot = CLIChatBot()
        bot.start_chat()
    else:
        root = tk.Tk()
        app = ChatGUI(root)
        root.mainloop()

if __name__ == "__main__":
    main()