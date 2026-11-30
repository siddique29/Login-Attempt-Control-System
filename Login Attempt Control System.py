```python
import time

# Login credentials
correct_username = "admin"
correct_password = "admin123"

# Maximum allowed attempts
max_attempts = 3

# Lockout duration in seconds
lock_time = 30

# Login system
def login_system():

    attempts = 0

    print("================================")
    print("       SECURE LOGIN SYSTEM")
    print("================================")

    while attempts < max_attempts:

        username = input("\nEnter username: ")
        password = input("Enter password: ")

        # Check login credentials
        if username == correct_username and password == correct_password:

            print("\nLogin successful!")
            print("Welcome,", username)
            return

        else:
            attempts += 1
            remaining = max_attempts - attempts

            print("\nIncorrect username or password!")

            if remaining > 0:
                print("Attempts remaining:", remaining)

            else:
                print("\nToo many incorrect attempts!")
                print("Account temporarily locked.")

                print("Please wait", lock_time, "seconds.")

                time.sleep(lock_time)

                print("\nAccount unlocked.")
                print("You can try logging in again.")

                attempts = 0

    print("\nLogin system closed.")


# Run program
if __name__ == "__main__":
    login_system()