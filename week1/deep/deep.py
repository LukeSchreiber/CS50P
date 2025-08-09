user_input = input("What is the answer to the universe and everything? ").strip().lower()

if user_input in ["42", "forty-two", "forty two"]:
    print("Yes")
else:
    print("No")
