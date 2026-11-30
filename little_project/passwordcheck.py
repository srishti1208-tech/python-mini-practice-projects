password = "srish345"

user_password = input("whats your password?")
print(password == user_password)
print(password != user_password)

print("------------------------------------------------")

passcode = "disclose50"

user_passcode = input("whats your passcode?")
print( passcode == passcode )
print( passcode != passcode ) 

print("--------------------------------------------------")

unread_messages = 0
age = 25
cart_total = 45
ticket_left = 8

print(f"has unread message (more then 0): {unread_messages > 0} ")
print(f"old enough to rent a car (25 or older): {age >= 25}")