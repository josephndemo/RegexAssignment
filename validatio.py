import re

# Function to validate email
def validate_email(email):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    if re.match(pattern, email):
        return "Valid"
    return "Invalid"


# Function to validate Kenyan phone number
def validate_phone(phone):
    pattern = r'^07\d{8}$'
    if re.match(pattern, phone):
        return "Valid"
    return "Invalid"


# Function to validate password
def validate_password(password):
    # At least 8 characters, contains letters and numbers
    pattern = r'^(?=.*[A-Za-z])(?=.*\d)[A-Za-z\d]{8,}$'
    if re.match(pattern, password):
        return "Valid"
    return "Invalid"


# Main program to accept user input
def main():
    email = input("Enter Email: ")
    phone = input("Enter Phone (07XXXXXXXX): ")
    password = input("Enter Password: ")

    print("\nResults:")
    print("Email:", validate_email(email))
    print("Phone:", validate_phone(phone))
    print("Password:", validate_password(password))


# Run the program
if __name__ == "__main__":
    main()