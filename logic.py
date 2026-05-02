"""
Logic file for the Student Grade Organizer project.

This file controls the PyQt6 window, validates student information,
calculates GPA, displays student records in the table, updates summary labels,
and saves valid student records into a CSV file.
"""

import csv
import os
from PyQt6.QtWidgets import *
from gui import *


class StudentGradeOrganizer(QMainWindow):
    """Main application window for the Student Grade Organizer."""
    
    def __init__(self) -> None:
        """Sets up the GUI, resets summary labels, connects the button, and focuses on the student ID entry."""
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.total_student_information_labels_reset()
        self.clicked_button_action()
        self.ui.enter_id_entry.setFocus()
    
    
    def total_student_information_labels_reset(self) -> None:
        """Resets the passed, failed, total students, and school average labels to zero."""
        self.ui.passed_label.setText("Passed: 0")
        self.ui.failed_label.setText("Failed: 0")
        self.ui.total_student_label.setText("Total Students: 0")
        self.ui.school_average_label.setText("School Average GPA: 0.0")
    
    def student_data(self) -> tuple[str, str, int, int, int, int, int]:
        """Gets student input from the GUI, validates the data, and returns the cleaned values."""
        student_id = self.ui.enter_id_entry.text().strip()
        student_name = self.ui.enter_name_entry.text().strip()
        student_math_grade = self.ui.enter_math_grade_entry.text().strip()
        student_science_grade = self.ui.enter_science_grade_entry.text().strip()
        student_english_grade = self.ui.enter_english_grade_entry.text().strip()
        student_history_grade = self.ui.enter_history_grade_entry.text().strip()
        student_spanish_grade = self.ui.enter_spanish_grade_entry.text().strip()
        
        if student_id == "":
            raise ValueError("Please Enter Student's Identification Number (Must Be 6 Digits Long).")
        
        if not student_id.isdigit():
            raise ValueError("Please Enter Student's Identification Number With Only Numbers.")
        
        if len(student_id) != 6:
            raise ValueError("Make Sure Student's Identification Number Is 6 Digits Long.")
        
        
        if student_name == "":
            raise ValueError("Please Enter Student's Name.")
        
        if not student_name.replace(" ", "").isalpha:
            raise ValueError("Please Enter Student's Name With Only Letters")
        
        
        if student_math_grade == "":
            raise ValueError("Please Enter Student's Math Grade")
        
        if not student_math_grade.isdigit():
            raise ValueError("Please Enter Student's Math Grade With Only Numbers")
        
        if student_science_grade == "":
            raise ValueError("Please Enter Student's Science Grade")
        
        if not student_science_grade.isdigit():
            raise ValueError("Please Enter Student's Science Grade With Only Numbers")
        
        if student_english_grade == "":
            raise ValueError("Please Enter Student's English Grade")
        
        if not student_english_grade.isdigit():
            raise ValueError("Please Enter Student's English Grade With Only Numbers")
        
        if student_history_grade == "":
            raise ValueError("Please Enter Student's History Grade")
        
        if not student_history_grade.isdigit():
            raise ValueError("Please Enter Student's History Grade With Only Numbers")
        
        if student_spanish_grade == "":
            raise ValueError("Please Enter Student's Spanish Grade")
        
        if not student_spanish_grade.isdigit():
            raise ValueError("Please Enter Student's Spanish Grade With Only Numbers")
        
        
        
        student_math_grade = int(student_math_grade)
        student_science_grade = int(student_science_grade)
        student_english_grade = int(student_english_grade)
        student_history_grade = int(student_history_grade)
        student_spanish_grade = int(student_spanish_grade)
        
        if student_math_grade < 0 or student_math_grade > 100:
            raise ValueError("Student's Math Grade Must Be Between 0 and 100")
        
        
        if student_science_grade < 0 or student_science_grade > 100:
            raise ValueError("Student's Science Grade Must Be Between 0 and 100")
        
        if student_english_grade < 0 or student_english_grade > 100:
            raise ValueError("Student's English Grade Must Be Between 0 and 100")
        
        if student_history_grade < 0 or student_history_grade > 100:
            raise ValueError("Student's History Grade Must Be Between 0 and 100")
        
        if student_spanish_grade < 0 or student_spanish_grade > 100:
            raise ValueError("Student's Spanish Grade Must Be Between 0 and 100")
        
        return student_id, student_name , student_math_grade, student_science_grade, student_english_grade, student_history_grade, student_spanish_grade
    
    
    def student_grade_point_average_calculation(self, student_math_grade: int, student_science_grade: int, student_english_grade: int, student_history_grade: int, student_spanish_grade: int) -> float:
        """Calculates the student's grade point average using the five subject grades."""
        student_grade_average = (student_math_grade + student_science_grade + student_english_grade + student_history_grade + student_spanish_grade) / 5
        
        student_grade_point_average = student_grade_average / 25
        
        return student_grade_point_average
    
    
    
    def did_student_pass(self, student_grade_point_average: float) -> str:
        """Determines whether the student passed or failed based on the GPA."""
        
        if student_grade_point_average >= 2.0:
            student_status = "Passed"
        else:
            student_status = "Failed"
        
        return student_status
    
    
    
    def student_information_to_table(self, student_id: str, student_name: str , student_math_grade: int, student_science_grade: int, student_english_grade: int, student_history_grade: int, student_spanish_grade: int, student_grade_point_average: float) -> None:
        """Adds the student's information and GPA to the table widget."""
        table_row_number = self.ui.tableWidget.rowCount()
        self.ui.tableWidget.insertRow(table_row_number)
        self.ui.tableWidget.setItem(table_row_number, 0, QTableWidgetItem(student_id))
        self.ui.tableWidget.setItem(table_row_number, 1, QTableWidgetItem(student_name))
        self.ui.tableWidget.setItem(table_row_number, 2, QTableWidgetItem(str(student_math_grade)))
        self.ui.tableWidget.setItem(table_row_number, 3, QTableWidgetItem(str(student_science_grade)))
        self.ui.tableWidget.setItem(table_row_number, 4, QTableWidgetItem(str(student_english_grade)))
        self.ui.tableWidget.setItem(table_row_number, 5, QTableWidgetItem(str(student_history_grade)))
        self.ui.tableWidget.setItem(table_row_number, 6, QTableWidgetItem(str(student_spanish_grade)))
        self.ui.tableWidget.setItem(table_row_number, 7, QTableWidgetItem(str(round(student_grade_point_average, 2))))
        
    def total_student_information_labels_update(self) -> None:
        """Updates the summary labels using the student records currently displayed in the table."""
        students_passed = 0
        students_failed = 0
        school_total_students = self.ui.tableWidget.rowCount()
        school_total_grade_point_average = 0
        
        for row in range(school_total_students):
            grade_point_average_row = self.ui.tableWidget.item(row, 7)
            
            if grade_point_average_row is not None:
                student_grade_point_average = float(grade_point_average_row.text())
                school_total_grade_point_average += student_grade_point_average
                
                student_status = self.did_student_pass(student_grade_point_average)
                if student_status == "Passed":
                    students_passed += 1
                else:
                    students_failed += 1
        
        
        if school_total_students > 0:
            school_average_grade_point_average = school_total_grade_point_average / school_total_students
        else:
            school_average_grade_point_average = 0
        
        
        self.ui.passed_label.setText(f"Passed: {students_passed}")
        self.ui.failed_label.setText(f"Failed: {students_failed}")
        self.ui.total_student_label.setText(f"Total Students: {school_total_students}")
        self.ui.school_average_label.setText(f"School Average GPA: {round(school_average_grade_point_average, 2)}")
        
    
    
    def reset_form_items(self) -> None:
        """Clears all student input fields and focuses back on the student ID entry."""
        self.ui.enter_id_entry.clear()
        self.ui.enter_name_entry.clear()
        self.ui.enter_math_grade_entry.clear()
        self.ui.enter_science_grade_entry.clear()
        self.ui.enter_english_grade_entry.clear()
        self.ui.enter_history_grade_entry.clear()
        self.ui.enter_spanish_grade_entry.clear()
        self.ui.enter_id_entry.setFocus()
        
    def save_student_information_to_csv_file(self, student_id: str, student_name: str , student_math_grade: int, student_science_grade: int, student_english_grade: int, student_history_grade: int, student_spanish_grade: int, student_grade_point_average: float) -> None:
        """Saves the student's information and GPA into a CSV file."""
        file_name = "studentrecords.csv"
        
        empty_file = not os.path.exists(file_name) or os.path.getsize(file_name) == 0
        with open(file_name, "a", newline="") as file:
            writer = csv.writer(file)
            
            if empty_file:
                writer.writerow(["Student ID", "Student Name", "Math Grade", "Science Grade", "English Grade", "History Grade", "Spanish Grade", "GPA"])
            
            writer.writerow([student_id, student_name, student_math_grade, student_science_grade, student_english_grade, student_history_grade, student_spanish_grade, round(student_grade_point_average,2)])
            
    def add_student_button(self) -> None:
        """Runs the full process of validating input, calculating GPA, adding the student to the table, saving to CSV, updating labels, and resetting the form."""
        try:
            student_id, student_name, student_math_grade, student_science_grade, student_english_grade, student_history_grade, student_spanish_grade = self.student_data()
            student_grade_point_average = self.student_grade_point_average_calculation(student_math_grade, student_science_grade, student_english_grade, student_history_grade, student_spanish_grade)
            self.student_information_to_table(student_id, student_name , student_math_grade, student_science_grade, student_english_grade, student_history_grade, student_spanish_grade, student_grade_point_average)
            self.save_student_information_to_csv_file(student_id, student_name , student_math_grade, student_science_grade, student_english_grade, student_history_grade, student_spanish_grade, student_grade_point_average)
            self.total_student_information_labels_update()
            self.reset_form_items()
            
            
        except ValueError as error:
            QMessageBox.warning(self, "Input Error", str(error))
        
        except Exception as error:
            
            QMessageBox.warning(self, "Error", str(error))
            
    
    def clicked_button_action(self) -> None:
        """Connects the Add Student button to the add student function."""
        self.ui.add_student_button.clicked.connect(self.add_student_button)


        
        
        

    
    