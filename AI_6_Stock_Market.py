def main():
    score = 0

    print("=====================================")
    print("      STOCK MARKET EXPERT SYSTEM (AI)")
    print("=====================================")

    # INPUT SECTION
    print("\nMarket Trend:")
    print("1. Rising\n2. Falling\n3. Stable")
    trend = int(input("Enter choice: "))

    print("\nPrice Level:")
    print("1. Low\n2. Medium\n3. High")
    price = int(input("Enter choice: "))

    print("\nRisk Level:")
    print("1. Low Risk\n2. Medium Risk\n3. High Risk")
    risk = int(input("Enter choice: "))

    print("\nTrading Volume:")
    print("1. Low\n2. Medium\n3. High")
    volume = int(input("Enter choice: "))

    print("\nAnalyzing Market Conditions...\n")

    # KNOWLEDGE BASE (RULES)
    # Trend Rules
    if trend == 1:
        print("Rule Applied: Rising Market (+2)")
        score += 2
    elif trend == 2:
        print("Rule Applied: Falling Market (-2)")
        score -= 2
    else:
        print("Rule Applied: Stable Market (+0)")

    # Price Rules
    if price == 1:
        print("Rule Applied: Low Price (+2)")
        score += 2
    elif price == 3:
        print("Rule Applied: High Price (-2)")
        score -= 2

    # Risk Rules
    if risk == 1:
        print("Rule Applied: Low Risk (+1)")
        score += 1
    elif risk == 3:
        print("Rule Applied: High Risk (-1)")
        score -= 1

    # Volume Rules
    if volume == 3:
        print("Rule Applied: High Volume (+1)")
        score += 1
    elif volume == 1:
        print("Rule Applied: Low Volume (-1)")
        score -= 1

    # FINAL DECISION
    print(f"\nFinal Score: {score}")

    if score >= 3:
        print("Decision: BUY (Strong Positive Signal)")
    elif score >= 1:
        print("Decision: HOLD (Moderate Market)")
    else:
        print("Decision: SELL (Negative Market)")

    print()


if __name__ == "__main__":
    main()



















###########################################################

# # Main Function
# def main():

#     # Variable to store total score
#     score = 0


#     # Display title
#     print("=====================================")

#     print("      STOCK MARKET EXPERT SYSTEM (AI)")

#     print("=====================================")



#     # INPUT SECTION

#     # Market Trend Input
#     print("\nMarket Trend:")

#     print("1. Rising\n2. Falling\n3. Stable")

#     trend = int(input("Enter choice: "))



#     # Price Level Input
#     print("\nPrice Level:")

#     print("1. Low\n2. Medium\n3. High")

#     price = int(input("Enter choice: "))



#     # Risk Level Input
#     print("\nRisk Level:")

#     print("1. Low Risk\n2. Medium Risk\n3. High Risk")

#     risk = int(input("Enter choice: "))



#     # Trading Volume Input
#     print("\nTrading Volume:")

#     print("1. Low\n2. Medium\n3. High")

#     volume = int(input("Enter choice: "))


#     # Display analysis message
#     print("\nAnalyzing Market Conditions...\n")



#     # KNOWLEDGE BASE (RULES)

#     # Trend Rules

#     # Rising Market
#     if trend == 1:

#         print("Rule Applied: Rising Market (+2)")

#         # Increase score
#         score += 2


#     # Falling Market
#     elif trend == 2:

#         print("Rule Applied: Falling Market (-2)")

#         # Decrease score
#         score -= 2


#     # Stable Market
#     else:

#         print("Rule Applied: Stable Market (+0)")



#     # Price Rules

#     # Low price considered good for buying
#     if price == 1:

#         print("Rule Applied: Low Price (+2)")

#         score += 2


#     # High price considered risky
#     elif price == 3:

#         print("Rule Applied: High Price (-2)")

#         score -= 2



#     # Risk Rules

#     # Low risk gives positive signal
#     if risk == 1:

#         print("Rule Applied: Low Risk (+1)")

#         score += 1


#     # High risk gives negative signal
#     elif risk == 3:

#         print("Rule Applied: High Risk (-1)")

#         score -= 1



#     # Volume Rules

#     # High trading volume is positive
#     if volume == 3:

#         print("Rule Applied: High Volume (+1)")

#         score += 1


#     # Low trading volume is negative
#     elif volume == 1:

#         print("Rule Applied: Low Volume (-1)")

#         score -= 1



#     # FINAL DECISION

#     # Display final score
#     print(f"\nFinal Score: {score}")



#     # Decision Rules

#     # Strong positive signal
#     if score >= 3:

#         print("Decision: BUY (Strong Positive Signal)")


#     # Moderate market
#     elif score >= 1:

#         print("Decision: HOLD (Moderate Market)")


#     # Negative market
#     else:

#         print("Decision: SELL (Negative Market)")


#     print()



# # Driver Code
# if __name__ == "__main__":

#     # Start program
#     main()



# #################

# THEORY
# Aim
# To implement a Stock Market Expert System using Python
# for BUY, HOLD, and SELL decision making.
# Theory
# A Stock Market Expert System is a Rule-Based Artificial
# Intelligence system that predicts investment decisions
# based on market conditions.

# The system takes:
# 1. Market Trend
# 2. Price Level
# 3. Risk Level
# 4. Trading Volume

# Using predefined rules,
# the system calculates a score.

# Based on the final score,
# the system suggests:
# 1. BUY
# 2. HOLD
# 3. SELL

# This is a Rule-Based Expert System.
# It does not use Machine Learning.
# Algorithm
# 1. Start program
# 2. Initialize score = 0
# 3. Take market trend input
# 4. Take price level input
# 5. Take risk level input
# 6. Take trading volume input
# 7. Apply predefined rules
# 8. Update score
# 9. Display final score
# 10. If score >= 3:
#         BUY
# 11. Else if score >= 1:
#         HOLD
# 12. Else:
#         SELL
# 13. End
# Advantages
# 1. Fast decision making
# 2. Easy to understand
# 3. Reduces manual analysis
# 4. Useful for beginners
# 5. Simple rule-based prediction
# Applications
# 1. Stock Market Analysis
# 2. Trading Systems
# 3. Financial Advisory Systems
# 4. Investment Recommendation Systems
# 5. AI-based Decision Systems
# Time Complexity

# O(1)

# Only fixed number of conditions checked.
# Space Complexity
# O(1)

# Because only fixed variables are used.






#     #########
#     questions

#     1. What is Expert System?
# AI system that mimics human expert decisions.

# 2. What type of AI used here?
# Rule-Based AI.

# 3. What is Knowledge Base?
# Collection of predefined rules.

# 4. Why score variable used?
# To calculate final market strength.

# 5. Why IF conditions used?
# To apply market rules.

# 6. What is inference engine?
# Logic applying rules to inputs.

# 7. Why low price gives positive score?
# Better buying opportunity.

# 8. Why high risk gives negative score?
# Investment becomes unsafe.

# 9. Does this system use Machine Learning?
# No.

# 10. Difference between Expert System and ML?

# Expert System:
# Uses fixed rules.

# Machine Learning:
# Learns from data.