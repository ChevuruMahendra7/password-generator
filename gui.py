import random
import string

def generate_password(length):

    uppercase = string.ascii_uppercase
    lowercase = string.ascii_lowercase
    numbers = string.digits

    all_characters = uppercase + lowercase + numbers

    password = []

    password.append(random.choice(uppercase))
    password.append(random.choice(lowercase))
    password.append(random.choice(numbers))

    while len(password) < length:
        character = random.choice(all_characters)
        password.append(character)

    random.shuffle(password)

    final_password = ""

    for character in password:
        final_password += character

    return final_password


if __name__ == "__main__":

    print("========== PASSWORD GENERATOR ==========")

    try:
        length = int(input("Enter Password Length: "))

        if length < 3:
            print("Password length must be at least 3.")

        else:
            password = generate_password(length)

            print("\nGenerated Password")
            print("----------------------------")
            print(password)
            print("----------------------------")

    except ValueError:
        print("Please enter a valid number.")
