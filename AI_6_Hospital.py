# Expert System for Hospital and Medical Facilities
# Rule-Based Medical Diagnosis System

def display_intro():
    print("==========================================")
    print(" HOSPITAL EXPERT SYSTEM ")
    print("==========================================")
    print("This system suggests possible diseases")
    print("based on the symptoms entered by the user.")
    print("Note: This is not a real medical diagnosis.")
    print("==========================================\n")


def get_symptoms():
    print("Available Symptoms:")
    print("1. fever")
    print("2. cough")
    print("3. headache")
    print("4. chest pain")
    print("5. fatigue")
    print("6. body pain")
    print("7. rash")
    print("8. stress")
    print("9. sore throat")
    print("10. breathing problem\n")

    symptoms = input("Enter symptoms separated by commas: ")
    symptom_list = symptoms.lower().split(',')

    cleaned_symptoms = []

    for symptom in symptom_list:
        cleaned_symptoms.append(symptom.strip())

    return cleaned_symptoms


def diagnose(symptoms):

    # Flu Rule
    if 'fever' in symptoms and 'cough' in symptoms:
        return {
            "disease": "Flu",
            "advice": "Drink fluids, take rest, and monitor temperature."
        }

    # COVID Rule
    elif 'fever' in symptoms and 'breathing problem' in symptoms:
        return {
            "disease": "COVID-19",
            "advice": "Get tested immediately and isolate yourself."
        }

    # Migraine Rule
    elif 'headache' in symptoms and 'stress' in symptoms:
        return {
            "disease": "Migraine",
            "advice": "Avoid stress and take proper rest."
        }

    # Viral Infection Rule
    elif 'rash' in symptoms and 'fever' in symptoms:
        return {
            "disease": "Viral Infection",
            "advice": "Consult a physician for proper medication."
        }

    # Heart Problem Rule
    elif 'chest pain' in symptoms:
        return {
            "disease": "Possible Heart Disease",
            "advice": "Seek emergency medical attention immediately."
        }

    # Common Cold Rule
    elif 'cough' in symptoms and 'sore throat' in symptoms:
        return {
            "disease": "Common Cold",
            "advice": "Take steam inhalation and warm fluids."
        }

    # Weakness Rule
    elif 'fatigue' in symptoms and 'body pain' in symptoms:
        return {
            "disease": "Weakness or Viral Fever",
            "advice": "Take proper nutrition and enough sleep."
        }

    # Default Rule
    else:
        return {
            "disease": "Unknown",
            "advice": "Please consult a doctor for detailed diagnosis."
        }


def display_result(result):
    print("\n==========================================")
    print(" DIAGNOSIS RESULT ")
    print("==========================================")
    print("Possible Disease :", result["disease"])
    print("Medical Advice   :", result["advice"])
    print("==========================================\n")


def ask_continue():
    choice = input("Do you want another diagnosis? (yes/no): ")
    return choice.lower() == "yes"


# Main Program
display_intro()

while True:

    user_symptoms = get_symptoms()

    result = diagnose(user_symptoms)

    display_result(result)

    if not ask_continue():
        print("\nThank you for using the Hospital Expert System.")
        print("Stay Healthy!")
        break






















    ###################################################################


# # Expert System for Hospital and Medical Facilities

# # Rule-Based Medical Diagnosis System


# # Function to display introduction
# def display_intro():

#     print("==========================================")

#     print(" HOSPITAL EXPERT SYSTEM ")

#     print("==========================================")

#     print("This system suggests possible diseases")

#     print("based on the symptoms entered by the user.")

#     # Warning message
#     print("Note: This is not a real medical diagnosis.")

#     print("==========================================\n")



# # Function to take symptoms from user
# def get_symptoms():

#     # Display available symptoms
#     print("Available Symptoms:")

#     print("1. fever")
#     print("2. cough")
#     print("3. headache")
#     print("4. chest pain")
#     print("5. fatigue")
#     print("6. body pain")
#     print("7. rash")
#     print("8. stress")
#     print("9. sore throat")
#     print("10. breathing problem\n")


#     # Input symptoms separated by commas
#     symptoms = input("Enter symptoms separated by commas: ")


#     # Convert into lowercase
#     # Split string using comma
#     symptom_list = symptoms.lower().split(',')


#     # Empty list to store cleaned symptoms
#     cleaned_symptoms = []


#     # Remove extra spaces
#     for symptom in symptom_list:

#         cleaned_symptoms.append(symptom.strip())


#     # Return final symptom list
#     return cleaned_symptoms



# # Diagnosis Function
# def diagnose(symptoms):


#     # Flu Rule
#     # If fever and cough present
#     if 'fever' in symptoms and 'cough' in symptoms:

#         return {

#             # Disease name
#             "disease": "Flu",

#             # Medical advice
#             "advice": "Drink fluids, take rest, and monitor temperature."
#         }



#     # COVID Rule
#     elif 'fever' in symptoms and 'breathing problem' in symptoms:

#         return {

#             "disease": "COVID-19",

#             "advice": "Get tested immediately and isolate yourself."
#         }



#     # Migraine Rule
#     elif 'headache' in symptoms and 'stress' in symptoms:

#         return {

#             "disease": "Migraine",

#             "advice": "Avoid stress and take proper rest."
#         }



#     # Viral Infection Rule
#     elif 'rash' in symptoms and 'fever' in symptoms:

#         return {

#             "disease": "Viral Infection",

#             "advice": "Consult a physician for proper medication."
#         }



#     # Heart Disease Rule
#     elif 'chest pain' in symptoms:

#         return {

#             "disease": "Possible Heart Disease",

#             "advice": "Seek emergency medical attention immediately."
#         }



#     # Common Cold Rule
#     elif 'cough' in symptoms and 'sore throat' in symptoms:

#         return {

#             "disease": "Common Cold",

#             "advice": "Take steam inhalation and warm fluids."
#         }



#     # Weakness Rule
#     elif 'fatigue' in symptoms and 'body pain' in symptoms:

#         return {

#             "disease": "Weakness or Viral Fever",

#             "advice": "Take proper nutrition and enough sleep."
#         }



#     # Default Rule
#     # If no rule matches
#     else:

#         return {

#             "disease": "Unknown",

#             "advice": "Please consult a doctor for detailed diagnosis."
#         }



# # Function to display result
# def display_result(result):

#     print("\n==========================================")

#     print(" DIAGNOSIS RESULT ")

#     print("==========================================")

#     # Display disease name
#     print("Possible Disease :", result["disease"])

#     # Display medical advice
#     print("Medical Advice   :", result["advice"])

#     print("==========================================\n")



# # Function to ask user whether to continue
# def ask_continue():

#     choice = input("Do you want another diagnosis? (yes/no): ")

#     # Returns True if user enters yes
#     return choice.lower() == "yes"



# # Main Program

# # Display intro message
# display_intro()


# # Infinite loop
# while True:


#     # Take symptoms from user
#     user_symptoms = get_symptoms()


#     # Diagnose disease
#     result = diagnose(user_symptoms)


#     # Display result
#     display_result(result)


#     # Exit condition
#     if not ask_continue():

#         print("\nThank you for using the Hospital Expert System.")

#         print("Stay Healthy!")

#         break






# ##############
#     THEORY
# Aim
# To implement a Rule-Based Expert System for Hospital and
# Medical Diagnosis using Python.
# Theory
# An Expert System is an Artificial Intelligence application
# that simulates the decision-making ability of a human expert.

# This system diagnoses possible diseases based on symptoms
# entered by the user.

# The program uses:
# 1. Rule-Based Logic
# 2. IF-ELIF Conditions
# 3. Knowledge Base of Symptoms

# The system compares symptoms entered by the user with
# predefined medical rules and provides:
# 1. Possible disease
# 2. Medical advice

# This is a rule-based expert system and not a real
# medical diagnosis system.
# Algorithm
# 1. Start program
# 2. Display available symptoms
# 3. Accept symptoms from user
# 4. Convert symptoms into lowercase
# 5. Remove extra spaces
# 6. Compare symptoms with predefined rules
# 7. If rule matches:
#       display disease and advice
# 8. Else:
#       display unknown disease message
# 9. Ask user to continue
# 10. Repeat until user exits
# 11. End
# Advantages
# 1. Fast diagnosis support
# 2. Easy to use
# 3. Reduces manual effort
# 4. Provides instant suggestions
# 5. Can be expanded easily
# Applications
# 1. Hospital Management Systems
# 2. Online Medical Assistance
# 3. Healthcare Chatbots
# 4. Medical Diagnosis Systems
# 5. Patient Support Systems
# Time Complexity

# O(n)

# Where n = number of diagnosis rules.
# Space Complexity
# O(n)

# Because symptom list and rules are stored in memory.




# ###########

# #questions

# 1. What is Expert System?
# AI system that mimics human expert decisions.

# 2. What type of AI used here?
# Rule-Based AI.

# 3. What is Knowledge Base?
# Collection of predefined rules.

# 4. What is Inference Engine?
# Logic that applies rules.

# 5. Why lower() used?
# Case-insensitive matching.

# 6. Why split(',') used?
# To separate symptoms.

# 7. Why strip() used?
# To remove extra spaces.

# 8. What happens if no rule matches?
# Default rule executes.

# 9. Can this system learn automatically?
# No.

# 10. Difference between Expert System and Machine Learning?

# Expert System:
# Uses fixed rules.

# Machine Learning:
# Learns from data.