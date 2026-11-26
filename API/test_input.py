name = input("Type a name with an apostrophe: ")
print(f"You typed: {name}")
print(f"Character codes: {[ord(c) for c in name]}")