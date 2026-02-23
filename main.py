FILE = "chat.txt"

while True:
    msg = input("Message (exit uchun 0): ")

    if msg == "0":
        break

    with open(FILE, "a") as f:
        f.write("User: " + msg + "\n")

    with open(FILE) as f:
        print("\n--- Chat ---")
        print(f.read())
