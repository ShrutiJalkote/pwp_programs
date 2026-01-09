class IncorrectPasswordError(Exception):
    pass
def validate_password(password):
    correct_password="Shruti@06"
    if password != correct_password:
        raise IncorrectPasswordError("Incorrect password entered.")
try:
    password=input("Enter the password:")
    validate_password(password)
    print("Password is correct!")
except IncorrectPasswordError as e:
    print(e)
