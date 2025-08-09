import validators


email = input("Email: ").strip()
print("Valid" if validators.email(email) else "Invalid")
