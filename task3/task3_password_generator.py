"""
Task 3: PASSWORD GENERATOR
A tool that generates strong and random passwords for users.
"""

import random
import string

def generate_password(length, include_uppercase=True, include_lowercase=True, 
                     include_digits=True, include_special=True):
    """
    Generate a random password of specified length.
    
    Args:
        length: Desired length of the password
        include_uppercase: Include uppercase letters (A-Z)
        include_lowercase: Include lowercase letters (a-z)
        include_digits: Include digits (0-9)
        include_special: Include special characters (!@#$%^&*()_+-=[]{}|;:,.<>?)
    
    Returns:
        Generated password string
    """
    characters = ""
    
    if include_uppercase:
        characters += string.ascii_uppercase
    if include_lowercase:
        characters += string.ascii_lowercase
    if include_digits:
        characters += string.digits
    if include_special:
        characters += "!@#$%^&*()_+-=[]{}|;:,.<>?"
    
    if not characters:
        raise ValueError("At least one character type must be selected!")
    
    if length < 1:
        raise ValueError("Password length must be at least 1!")
    
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

def get_password_length():
    """Get valid password length from user."""
    while True:
        try:
            length = int(input("Enter the desired password length: ").strip())
            if length < 1:
                print("✗ Password length must be at least 1!")
                continue
            if length > 100:
                print("✗ Password length is too long! Maximum is 100.")
                continue
            return length
        except ValueError:
            print("✗ Invalid input! Please enter a valid number.")

def get_yes_no(prompt, default=True):
    """Get yes/no input from user."""
    while True:
        response = input(prompt).strip().lower()
        if response in ['yes', 'y']:
            return True
        elif response in ['no', 'n']:
            return False
        elif response == '':
            return default
        else:
            print("✗ Please enter 'yes' or 'no'.")

def calculate_strength(password):
    """Calculate password strength."""
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_special = any(c in "!@#$%^&*()_+-=[]{}|;:,.<>?" for c in password)
    
    criteria_count = sum([has_upper, has_lower, has_digit, has_special])
    length_score = min(len(password) / 12, 1.0)  # Optimal length is 12+
    
    strength_score = (criteria_count / 4) * 0.6 + length_score * 0.4
    
    if strength_score >= 0.8:
        return "Strong"
    elif strength_score >= 0.5:
        return "Medium"
    else:
        return "Weak"

def main():
    print("="*60)
    print("PASSWORD GENERATOR")
    print("="*60)
    
    while True:
        print("\nPassword Configuration:")
        print("-"*60)
        
        length = get_password_length()
        
        print("\nCharacter Types (Press Enter for default 'Yes'):")
        include_uppercase = get_yes_no("Include uppercase letters (A-Z)? [Yes]: ", True)
        include_lowercase = get_yes_no("Include lowercase letters (a-z)? [Yes]: ", True)
        include_digits = get_yes_no("Include digits (0-9)? [Yes]: ", True)
        include_special = get_yes_no("Include special characters (!@#$%...)? [Yes]: ", True)
        
        if not any([include_uppercase, include_lowercase, include_digits, include_special]):
            print("\n✗ Error: At least one character type must be selected!")
            continue
        
        try:
            password = generate_password(
                length, 
                include_uppercase, 
                include_lowercase, 
                include_digits, 
                include_special
            )
            
            strength = calculate_strength(password)
            
            print("\n" + "="*60)
            print("GENERATED PASSWORD")
            print("="*60)
            print(f"Password: {password}")
            print(f"Length: {len(password)} characters")
            print(f"Strength: {strength}")
            print("="*60)
            
        except ValueError as e:
            print(f"\n✗ Error: {e}")
        
        # Ask if user wants to generate another password
        continue_choice = input("\nDo you want to generate another password? (yes/no): ").strip().lower()
        if continue_choice not in ['yes', 'y']:
            print("\nThank you for using the Password Generator!")
            break

if __name__ == "__main__":
    main()
