# AI CHATBOT FOR CUSTOMER SUPPORT

import re

# KNOWLEDGE BASE (DICTIONARY)
responses = {

    'hello|hi|hey':
    'Hello! Welcome to TechSupport Bot.\n'
    'How can I help you today?',

    'price|cost|plan|subscription':
    'We offer three plans:\n'
    '1. Basic Plan  : $9 per month\n'
    '2. Pro Plan    : $19 per month\n'
    '3. Enterprise Plan : $49 per month\n'
    'Please tell me which plan you are interested in.',

    'refund|money back':
    'You can request a refund within 7 days of purchase.\n'
    'The amount will be returned within 5 to 7 working days.',

    'cancel|unsubscribe':
    'You can cancel your subscription anytime.\n'
    'No extra charges will be applied.\n'
    'Please provide your registered email to continue.',

    'feature|features|services':
    'Our services include:\n'
    '- Cloud Storage\n'
    '- Real-Time Collaboration\n'
    '- Analytics Dashboard\n'
    '- 24/7 Customer Support',

    'problem|issue|error|bug':
    'Please describe your issue in detail.\n'
    'Include any error message and device information.',

    'internet|network|wifi':
    'Please restart your router and check the network cable.\n'
    'If the issue continues, contact technical support.',

    'slow|hanging|lag':
    'Your system may be running slowly due to low memory.\n'
    'Please restart the computer and clear temporary files.',

    'printer':
    'Please check printer connection, paper availability,\n'
    'and printer driver installation.',

    'keyboard|mouse':
    'Please reconnect the device or replace the battery.\n'
    'You can also try another USB port.',

    'password|login':
    'Please click on "Forgot Password" to reset your password.',

    'payment|transaction':
    'Your payment may take a few minutes to process.\n'
    'Please check your bank statement once.',

    'delivery|shipping':
    'Your order will be delivered within 3 to 5 working days.',

    'human|agent|representative':
    'Connecting you to a human support agent.\n'
    'Please wait...',

    'help':
    'You can ask about:\n'
    '- Pricing\n'
    '- Refund\n'
    '- Cancellation\n'
    '- Features\n'
    '- Internet Problems\n'
    '- Printer Issues\n'
    '- Login Problems\n'
    '- Payment Issues',

    'thank|thanks':
    'You are welcome!\n'
    'Let me know if you need anything else.',

    'bye|goodbye|exit':
    'Thank you for contacting TechSupport Bot.\n'
    'Goodbye!'
}


# FUNCTION TO GET RESPONSE
def get_response(user_input):

    user_input = user_input.lower().strip()

    for pattern, reply in responses.items():

        if re.search(pattern, user_input):
            return reply

    return "Sorry! I did not understand your query.\nPlease type 'help' for available options."


# MAIN CHATBOT FUNCTION
def chatbot():

    print("=====================================")
    print("        TECH SUPPORT CHATBOT")
    print("=====================================")

    print("Type 'bye' to exit the chatbot.\n")

    while True:

        user_input = input("You: ")

        response = get_response(user_input)

        print("\nBot:", response, "\n")

        # EXIT CONDITION
        if re.search(r'bye|goodbye|exit', user_input.lower()):
            break


# DRIVER CODE

chatbot()












#########################################################



# # AI CHATBOT FOR CUSTOMER SUPPORT

# # Import Regular Expression library
# import re


# # KNOWLEDGE BASE (DICTIONARY)

# # Dictionary stores:
# # pattern : response

# responses = {

#     # Greeting patterns
#     'hello|hi|hey':

#     # Bot response
#     'Hello! Welcome to TechSupport Bot.\n'
#     'How can I help you today?',


#     # Pricing related queries
#     'price|cost|plan|subscription':

#     'We offer three plans:\n'
#     '1. Basic Plan  : $9 per month\n'
#     '2. Pro Plan    : $19 per month\n'
#     '3. Enterprise Plan : $49 per month\n'
#     'Please tell me which plan you are interested in.',


#     # Refund related queries
#     'refund|money back':

#     'You can request a refund within 7 days of purchase.\n'
#     'The amount will be returned within 5 to 7 working days.',


#     # Cancellation queries
#     'cancel|unsubscribe':

#     'You can cancel your subscription anytime.\n'
#     'No extra charges will be applied.\n'
#     'Please provide your registered email to continue.',


#     # Features and services queries
#     'feature|features|services':

#     'Our services include:\n'
#     '- Cloud Storage\n'
#     '- Real-Time Collaboration\n'
#     '- Analytics Dashboard\n'
#     '- 24/7 Customer Support',


#     # Technical issue queries
#     'problem|issue|error|bug':

#     'Please describe your issue in detail.\n'
#     'Include any error message and device information.',


#     # Internet problem queries
#     'internet|network|wifi':

#     'Please restart your router and check the network cable.\n'
#     'If the issue continues, contact technical support.',


#     # Slow system queries
#     'slow|hanging|lag':

#     'Your system may be running slowly due to low memory.\n'
#     'Please restart the computer and clear temporary files.',


#     # Printer issue queries
#     'printer':

#     'Please check printer connection, paper availability,\n'
#     'and printer driver installation.',


#     # Keyboard and mouse issue queries
#     'keyboard|mouse':

#     'Please reconnect the device or replace the battery.\n'
#     'You can also try another USB port.',


#     # Login problem queries
#     'password|login':

#     'Please click on "Forgot Password" to reset your password.',


#     # Payment related queries
#     'payment|transaction':

#     'Your payment may take a few minutes to process.\n'
#     'Please check your bank statement once.',


#     # Delivery related queries
#     'delivery|shipping':

#     'Your order will be delivered within 3 to 5 working days.',


#     # Human support request
#     'human|agent|representative':

#     'Connecting you to a human support agent.\n'
#     'Please wait...',


#     # Help command
#     'help':

#     'You can ask about:\n'
#     '- Pricing\n'
#     '- Refund\n'
#     '- Cancellation\n'
#     '- Features\n'
#     '- Internet Problems\n'
#     '- Printer Issues\n'
#     '- Login Problems\n'
#     '- Payment Issues',


#     # Thank you response
#     'thank|thanks':

#     'You are welcome!\n'
#     'Let me know if you need anything else.',


#     # Exit keywords
#     'bye|goodbye|exit':

#     'Thank you for contacting TechSupport Bot.\n'
#     'Goodbye!'
# }



# # FUNCTION TO GET RESPONSE

# # This function checks user input and returns matching response
# def get_response(user_input):

#     # Convert input to lowercase
#     # Remove extra spaces
#     user_input = user_input.lower().strip()

#     # Traverse all patterns in dictionary
#     for pattern, reply in responses.items():

#         # Search pattern using regex
#         if re.search(pattern, user_input):

#             # Return matching reply
#             return reply


#     # Default response if no pattern matches
#     return "Sorry! I did not understand your query.\nPlease type 'help' for available options."



# # MAIN CHATBOT FUNCTION
# def chatbot():

#     # Display chatbot title
#     print("=====================================")
#     print("        TECH SUPPORT CHATBOT")
#     print("=====================================")

#     print("Type 'bye' to exit the chatbot.\n")


#     # Infinite loop for continuous conversation
#     while True:

#         # Take user input
#         user_input = input("You: ")

#         # Get chatbot response
#         response = get_response(user_input)

#         # Display response
#         print("\nBot:", response, "\n")


#         # EXIT CONDITION

#         # If user types bye/goodbye/exit
#         if re.search(r'bye|goodbye|exit', user_input.lower()):

#             # Stop chatbot
#             break


# # DRIVER CODE

# # Start chatbot
# chatbot()








# ########
# PPR
# THEORY
# Aim
# To implement an AI based Customer Support Chatbot using Pythonand Regular Expressions for handling user queries.

# Theory
# A Chatbot is an Artificial Intelligence application that simulateshuman conversation.This program implements a Rule-Based Chatbot using:1. Dictionary2. Regular Expressions3. Keyword MatchingThe chatbot accepts user queries and searches for matchingkeywords using regular expressions.If a matching pattern is found,the chatbot returns a predefined response.This chatbot can answer queries related to:- Pricing- Refund- Login- Payment- Internet Problems- Printer Issues- Customer SupportThe chatbot continues conversation until user types:bye / goodbye / exit

# Algorithm
# 1. Start program2. Create knowledge base using dictionary3. Accept user input4. Convert input into lowercase5. Search matching pattern using regex6. If match found:      display corresponding reply7. Else:      display default message8. If user types exit keyword:      stop chatbot9. End

# Advantages
# 1. Fast customer support2. Available 24/73. Reduces human workload4. Easy to implement5. Handles multiple queries quickly

# Applications
# 1. Customer Support Systems2. Banking Chatbots3. E-commerce Websites4. Technical Support5. Hospital Assistance Systems

# Time Complexity
# O(n)O(n)O(n)
# Where n = number of patterns in knowledge base.

# Space Complexity
# O(n)Because responses are stored in dictionary.







# #######
# #questions

# 1. What is Chatbot?
# Program that simulates human conversation.

# 2. What type of chatbot is this?
# Rule-Based Chatbot.

# 3. Does this chatbot use Machine Learning?
# No.

# 4. Why dictionary used?
# To store pattern-response pairs.

# 5. Why regex used?
# Flexible keyword matching.

# 6. What is re.search()?
# Searches pattern inside string.

# 7. Why lower() used?
# Case-insensitive matching.

# 8. Why strip() used?
# Removes extra spaces.

# 9. What is fallback response?
# Default reply when no pattern matches.

# 10. Difference between rule-based and AI chatbot?

# Rule-Based:
# Fixed rules.

# AI Chatbot:
# Learns from data.
