import re

def check_password(password):
    score = 0
    
    # 1. Length check
    if len(password) >= 8:
        score += 1
        
    # 2. Uppercase check
    if re.search("[A-Z]", password):
        score += 1
        
    # 3. Lowercase check
    if re.search("[a-z]", password):
        score += 1
        
    # 4. Number check
    if re.search("[0-9]", password):
        score += 1
        
    # 5. Symbol check
    if re.search("[!@#$%^&*]", password):
        score += 1
        
    # Final evaluation
    if score <= 2:
        return "Weak"
    elif score == 3 or score == 4:
        return "Medium"
    else:
        return "Strong"

# Test it
pwd = input("Enter password: ")
print("Strength:", check_password(pwd))