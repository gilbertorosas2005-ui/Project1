

"""
Logic file for the Total Calories Calculator project.

This file controls the PyQt6 window, validates user input, calculates health
information, displays results on the GUI, and saves valid data to a CSV file.

Chatgpt was used to assist me in coming up with creative and informative docstrings and assisting with typestring help for maximum efficiency
"""


import csv
import os

from PyQt6.QtWidgets import *
from gui import *

class Total_Calories_Calculator(QMainWindow):
    
    """Main application window for the total calories calculator."""
    
    def __init__(self) -> None: # Chatgpt was used here to helping everything get setup correctly
        """Sets up the GUI, connects the button, resets result labels, and focuses on the first name entry."""
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.clicked_button_action()
        self.reset_result_labels()
        self.ui.first_name_entry.setFocus()

        
    def user_data(self) -> tuple[str, str, str, int, int, str, str]:
        
        """Gets user input from the GUI, validates the data, and returns the cleaned values."""
            
        first_name_entry = self.ui.first_name_entry.text().strip()
        last_name_entry = self.ui.last_name_entry.text().strip()
        user_age = self.ui.age_entry.text().strip()
        user_weight = self.ui.weight_entry.text().strip()
        user_height = self.ui.height_dropdown.currentText()
        user_activity = self.ui.activity_dropdown.currentText()
            
                
        if first_name_entry == "":
            first_name_entry = "NA"    
        elif not first_name_entry.isalpha():
            raise ValueError("Please Enter Your First Name With Only Letters.  ex. John ")
                                
                
            
        if last_name_entry == "":
            last_name_entry = "NA"
        elif not last_name_entry.isalpha():
            raise ValueError("Please Enter Your Last Name With Only Letters. ex. Doe")
            
            
            
            
        if self.ui.male_radio_button.isChecked():
            user_gender = "Male"
        elif self.ui.female_radio_button.isChecked():
            user_gender = "Female"
        else:
            raise ValueError("Please Select Your Gender.")
            
            
            
            
        if user_age == "":
            raise ValueError("Please Enter Your Age  ex. 26")
            
        if not user_age.isdigit():
            raise ValueError("Please Enter A Valid Age  ex. 26")
            
            
            
            
        if user_weight == "":
            raise ValueError("Please Enter Your Weight (lbs) ex. 170")
            
        if not user_weight.isdigit():
            raise ValueError("Please Enter A Valid Weight (lbs) ex. 170")
            
            
            
            
        if user_height == "":
            raise ValueError("Please Select Your Height From The Dropdown Menu.")
            
            
        if user_activity == "":
            raise ValueError("Please Select Your Activity Level From The Dropdown Menu.")
        
        
        user_age = int(user_age)
        user_weight = int(user_weight)
            
            
        return first_name_entry, last_name_entry, user_gender, user_age, user_weight, user_height, user_activity
       
       
       
    def convert_height_to_inches(self, user_height: str) -> int: # Chatgpt was used here since I had to come up with a method to convert height from feet to inches inorder to use formulas
        
        """Converts the selected height from the dropdown into total inches."""
         
        if user_height == "4ft 7in":
            return 55
            
        elif user_height == "4ft 8in":
            return 56
            
        elif user_height == "4ft 9in":
            return 57
            
        elif user_height == "4ft 10in":
            return 58
            
        elif user_height == "4ft 11in":
            return 59
            
        elif user_height == "5ft":
            return 60
            
        elif user_height == "5ft 1in":
            return 61
            
        elif user_height == "5ft 2in":
            return 62
            
        elif user_height == "5ft 3in":
            return 63
            
        elif user_height == "5ft 4in":
            return 64
            
        elif user_height == "5ft 5in":
            return 65
            
        elif user_height == "5ft 6in":
            return 66
            
        elif user_height == "5ft 7in":
            return 67
            
        elif user_height == "5ft 8in":
            return 68
            
        elif user_height == "5ft 9in":
            return 69
            
        elif user_height == "5ft 10in":
            return 70
            
        elif user_height == "5ft 11in":
            return 71
            
        elif user_height == "6ft":
            return 72
            
        elif user_height == "6ft 1in":
            return 73
            
        elif user_height == "6ft 2in":
            return 74
            
        elif user_height == "6ft 3in":
            return 75
            
        elif user_height == "6ft 4in":
            return 76
            
        elif user_height == "6ft 5in":
            return 77
            
        elif user_height == "6ft 6in":
            return 78
            
        elif user_height == "6ft 7in":
            return 79
            
        elif user_height == "6ft 8in":
            return 80
            
        elif user_height == "6ft 9in":
            return 81
            
        elif user_height == "6ft 10in":
            return 82
            
        elif user_height == "6ft 11in":
            return 83
            
        elif user_height == "7ft":
            return 84
        else:
            raise ValueError("Please Select Your Height From The Dropdown Menu")
        
        
        
    def basal_metabolic_rate_calories_calculation(self, user_gender: str, user_age: int, user_weight: int, user_height: str) -> float:
        
        """Calculates the user's basal metabolic rate calories using gender, age, weight, and height."""
            
        user_height_in_inches = self.convert_height_to_inches(user_height)
            
        height_in_inches_to_centimeters = user_height_in_inches * 2.54
            
        convert_weight_to_kilograms = user_weight / 2.205
            
            
        if user_gender == "Male":
            user_bmr_calories = (10 * convert_weight_to_kilograms) + (6.25 * height_in_inches_to_centimeters) - (5 * user_age) + 5
            
        elif user_gender == "Female":
            user_bmr_calories = (10 * convert_weight_to_kilograms) + (6.25 * height_in_inches_to_centimeters) - (5 * user_age) - 161
                
        else:
            raise ValueError("Please Select Your Gender.")
            
            
        return user_bmr_calories
        
    def maintenance_calories_calculation(self, user_bmr_calories: float , user_activity: str) -> float:
        
        """Calculates the user's maintenance calories based on BMR and selected activity level."""
            
        if user_activity == "Sedentary (Office job)":
            user_maintenance_calories = user_bmr_calories * 1.2
                
        elif user_activity == "Light Exercise (1 - 2 days per week)":
            user_maintenance_calories = user_bmr_calories * 1.375
            
        elif user_activity == "Moderate Exercise ( 3 - 5 days per week)":
            user_maintenance_calories = user_bmr_calories * 1.55
            
        elif user_activity == "Heavy Exercise (6 - 7 days per week)":
            user_maintenance_calories = user_bmr_calories * 1.725
            
        elif user_activity == "Athlete (2x per day)":
            user_maintenance_calories = user_bmr_calories * 1.9
            
        else:
            raise ValueError("Please Select Your Activity Level From Dropdown Menu")
            
        return user_maintenance_calories
        
        
        
    def ideal_weight_calculation(self, user_height: str, user_gender: str) -> int:
        
        """Calculates the user's estimated ideal weight based on height and gender."""
            
        user_height_in_inches = self.convert_height_to_inches(user_height)
            
        inches_over_first_five_feet = user_height_in_inches - 60
            
        if user_gender == "Male":
            user_ideal_weight = 106 + (6 * inches_over_first_five_feet)
                
        elif user_gender == "Female":
            user_ideal_weight = 100 + (5 * inches_over_first_five_feet)
            
        else:
            raise ValueError("Please Select Your Gender")
            
        return user_ideal_weight
        
        
        
    def body_mass_index_calculation(self, user_weight: int, user_height: str) -> float:
        
        """Calculates the user's body mass index using weight in pounds and height in inches."""
            
        user_height_in_inches = self.convert_height_to_inches(user_height)
            
        user_height_squared = user_height_in_inches ** 2
            
            
        user_bmi = (user_weight / user_height_squared) * 703
            
        return user_bmi



    def extra_calories_options(self, user_bmr_calories: float) -> tuple[float, float, float, float]:
        
        
        """Calculates calorie estimates for multiple activity levels using the user's BMR."""
         
        user_sedentary_calories = user_bmr_calories * 1.2
        user_moderate_exercise_calories = user_bmr_calories * 1.55
        user_heavy_exercise_calories = user_bmr_calories * 1.725
        user_athlete_exercise_calories = user_bmr_calories * 1.9
        
        return user_sedentary_calories, user_moderate_exercise_calories, user_heavy_exercise_calories, user_athlete_exercise_calories
    
    
    def save_to_csv_file(self, first_name: str, last_name: str, user_gender: str, user_age: int, user_weight: int, user_height: str, user_activity: str, user_maintenance_calories: float, user_ideal_weight: int, user_bmi: float , user_bmr_calories: float, user_sedentary_calories: float, user_moderate_exercise_calories: float, user_heavy_exercise_calories: float, user_athlete_exercise_calories: float) -> None: # Chatgpt was used since I added a title row late and it wouldn't register it
        
        
        """Saves the user's information and calculated results into a CSV file."""
        
        file_name = "calorie_information.csv"
        empty_file = not os.path.exists(file_name) or os.path.getsize(file_name) == 0
        
        
        with open(file_name, "a", newline="") as file:
            writer = csv.writer(file)
            
            if empty_file:
                writer.writerow(["First Name", "Last Name", "Gender", "Age", "Weight", "Height", "Activity Level", "Maintenance Calories", "Ideal Weight", "BMI Score", "Basal Metabolic Rate Calories", "Sedentary Exercise Calories", "Moderate Exercise Calories", "Heavy Exercise Calories", "Athlete Exercise Calories"])
            
            
            writer.writerow([first_name, last_name, user_gender, user_age, user_weight, user_height, user_activity, round(user_maintenance_calories), user_ideal_weight, round(user_bmi),round(user_bmr_calories), round(user_sedentary_calories), round(user_moderate_exercise_calories), round(user_heavy_exercise_calories), round(user_athlete_exercise_calories)])

    

    
    
    def display_results_on_ui(self, user_bmr_calories: float, user_maintenance_calories: float, user_ideal_weight: int, user_bmi: float, user_sedentary_calories: float, user_moderate_exercise_calories: float, user_heavy_exercise_calories: float, user_athlete_exercise_calories: float) -> None: # Chatgpt was used in assisting me round the numbers to get whole numbers
        
        """Displays the calculated calorie, BMI, BMR, and ideal weight results on the GUI labels."""
        
        self.ui.your_maintenance_calories_label.setText(f"Your Maintenance Calories: {round(user_maintenance_calories)}")
        self.ui.ideal_weight_label.setText(f"Ideal Weight: {round(user_ideal_weight)}")
        self.ui.bmi_score_label.setText(f"BMI Score: {round(user_bmi)}")
        self.ui.bmr_calories.setText(f"Basal Metablic Rate Calories: {round(user_bmr_calories)}")
        self.ui.sedentary_calories.setText(f"Sedentary Exercise Calories: {round(user_sedentary_calories)}")
        self.ui.moderate_calories.setText(f"Moderate Exercise Calories: {round(user_moderate_exercise_calories)}")
        self.ui.heavy_calories.setText(f"Heavy Exercise Calories: {round(user_heavy_exercise_calories)}")
        self.ui.athlete_calories.setText(f"Athlete Calories: {round(user_athlete_exercise_calories)}")
        
    
        
     
    def reset_form(self) -> None: # Chatgpt was used for radio buttons and dropdown menus, helping me reset the information when add person was clicked
        
        """Clears the input fields, resets dropdowns and radio buttons, and focuses on the first name entry."""
        
        self.ui.first_name_entry.clear()
        self.ui.last_name_entry.clear()
        self.ui.age_entry.clear()
        self.ui.weight_entry.clear()
        self.ui.height_dropdown.setCurrentIndex(0)
        self.ui.activity_dropdown.setCurrentIndex(0)
        self.ui.male_radio_button.setAutoExclusive(False)
        self.ui.female_radio_button.setAutoExclusive(False)
        self.ui.male_radio_button.setChecked(False)
        self.ui.female_radio_button.setChecked(False)
        self.ui.male_radio_button.setAutoExclusive(True)
        self.ui.female_radio_button.setAutoExclusive(True)
        self.ui.first_name_entry.setFocus()
        
        
    def reset_result_labels(self) -> None: #Chatgpt was used because the labels kept dissapearing when clicking add person
        
        """Resets the result labels back to their default text."""
        
        self.ui.your_maintenance_calories_label.setText("Your Maintenance Calories: ")
        self.ui.ideal_weight_label.setText("Ideal Weight: ")
        self.ui.bmi_score_label.setText("BMI score: ")
        self.ui.bmr_calories.setText("Basal Metabolic Rate Calories: ")
        self.ui.sedentary_calories.setText("Sedentary Exercise Calories: ")
        self.ui.moderate_calories.setText("Moderate Exercise Calories: ")
        self.ui.heavy_calories.setText("Heavy Exercise Calories: ")
        self.ui.athlete_calories.setText("Athlete Calories: ")
        
        
    
        
    def add_person(self) -> None: #Chatgpt was used to assist me with the add person button and how it was going to organize code into the csv file
        
        """Runs the full process of validating input, calculating results, displaying results, saving to CSV, and resetting the form."""
        
        try:
            first_name, last_name, user_gender, user_age, user_weight, user_height, user_activity = self.user_data()
            
            user_bmr_calories = self.basal_metabolic_rate_calories_calculation(user_gender, user_age, user_weight, user_height)
            
            user_maintenance_calories = self.maintenance_calories_calculation(user_bmr_calories , user_activity)
            
            user_bmi = self.body_mass_index_calculation(user_weight, user_height)
            
            user_ideal_weight = self.ideal_weight_calculation(user_height, user_gender)
            
            user_sedentary_calories, user_moderate_exercise_calories, user_heavy_exercise_calories, user_athlete_exercise_calories = self.extra_calories_options(user_bmr_calories)
            
            self.display_results_on_ui(user_bmr_calories, user_maintenance_calories, user_ideal_weight, user_bmi, user_sedentary_calories, user_moderate_exercise_calories, user_heavy_exercise_calories, user_athlete_exercise_calories)
            
            self.save_to_csv_file(first_name, last_name, user_gender, user_age, user_weight, user_height, user_activity, user_maintenance_calories, user_ideal_weight, user_bmi, user_bmr_calories, user_sedentary_calories, user_moderate_exercise_calories, user_heavy_exercise_calories, user_athlete_exercise_calories)
        
        
            self.reset_form()
        
        except ValueError as error: #Used chatgpt to help me with exception handling
            QMessageBox.warning(self, "Input Error", str(error))
        
        
        except Exception as error: #Used chatgpt to help me with exception handling
            QMessageBox.warning(self, "File Error", str(error))
        

  
      
    
    def clicked_button_action(self) -> None: #Used chatgpt with confusion on how buttons were going to work
        
        """Connects the Add Person button to the add_person function."""
        
        self.ui.add_person_button.clicked.connect(self.add_person)
        
            
    
    
        
        
    
            
                
             
            
                
            