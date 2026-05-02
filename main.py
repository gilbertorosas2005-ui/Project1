"""
Main file for the Student Grade Organizer project.

This file starts the PyQt6 application, creates the main window,
and runs the program.
"""
import sys
from PyQt6.QtWidgets import *
from gui import *
from logic import *

def main() -> None:
    """Creates and runs the Student Grade Organizer application."""
    application = QApplication(sys.argv)
    window = StudentGradeOrganizer()
    window.show()
    sys.exit(application.exec())
    
if __name__ == "__main__":
    main()