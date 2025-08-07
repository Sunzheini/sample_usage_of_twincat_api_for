import tkinter
from tkinter import *


class SmallGui:
    """A small GUI using tkinter"""
    def __init__(self, commands: dict):
        self.commands = commands
        self.window = self.create_window()
        self.button = self.create_start_button(self.window, commands['start_command'])

    @staticmethod
    def create_window() -> tkinter.Tk:
        """
        Create the main window
        :return: tkinter.Tk
        """
        win = Tk()
        win.geometry('500x500')
        win.title('Small GUI')
        win.config(background='grey')

        return win

    @staticmethod
    def create_start_button(win, start_command:object) -> tkinter.Button:
        """
        Create the start button
        :param win: tkinter.Tk
        :param start_command: the start command
        :return: tkinter.Button
        """
        button = None

        if win is not None and start_command is not None:
            button = Button(
                win,
                text='Start',
                command=lambda: button.config(text=start_command()),
                font=("Comic Sans", 15),
                fg='#00FF00',
                bg='black',
                cursor='hand2',
                activeforeground='#00FF00',
                activebackground='black',
            )
            button.place(x=220, y=100)

        return button

    def run(self) -> None:
        """
        Run the GUI
        :return: None
        """
        self.window.mainloop()
