import random
import string
import sys

def generate_password(length, use_uppercase=True, use_lowercase=True, use_digits=True, use_special=True):
    """
    Generate a random password based on specified criteria.
    
    Args:
        length (int): Length of the password
        use_uppercase (bool): Include uppercase letters
        use_lowercase (bool): Include lowercase letters
        use_digits (bool): Include digits
        use_special (bool): Include special characters
    
    Returns:
        str: Generated password
    """
    characters = ""
    
    if use_uppercase:
        characters += string.ascii_uppercase
    if use_lowercase:
        characters += string.ascii_lowercase
    if use_digits:
        characters += string.digits
    if use_special:
        characters += string.punctuation
    
    if not characters:
        raise ValueError("At least one character type must be selected")
    
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

def main():
    # Check for command-line arguments
    if len(sys.argv) > 1:
        # Command-line mode
        try:
            length = int(sys.argv[1])
            if length < 4:
                print("Password length must be at least 4 characters.")
                return
            
            # Default to all character types in CLI mode
            password = generate_password(length)
            print(password)
        except ValueError:
            print("Please provide a valid number for password length.")
            print(f"Usage: python password_generator.py <length>")
    else:
        # Interactive mode
        print("=" * 50)
        print("Password Generator")
        print("=" * 50)
        
        # Get password length from user
        while True:
            try:
                length = int(input("Enter the desired password length (minimum 4): "))
                if length < 4:
                    print("Password length must be at least 4 characters.")
                else:
                    break
            except ValueError:
                print("Please enter a valid number.")
        
        # Get complexity preferences
        print("\nSelect character types to include (y/n):")
        use_uppercase = input("Include uppercase letters (A-Z)? [y/n]: ").lower() == 'y'
        use_lowercase = input("Include lowercase letters (a-z)? [y/n]: ").lower() == 'y'
        use_digits = input("Include digits (0-9)? [y/n]: ").lower() == 'y'
        use_special = input("Include special characters (!@#$%^&*)? [y/n]: ").lower() == 'y'
        
        # Generate password
        try:
            password = generate_password(length, use_uppercase, use_lowercase, use_digits, use_special)
            print("\n" + "=" * 50)
            print(f"Generated Password: {password}")
            print("=" * 50)
        except ValueError as e:
            print(f"\nError: {e}")
            print("Please select at least one character type.")

if __name__ == "__main__":
    main()
