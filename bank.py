reply = input("Greeting: ").strip().lower()

if reply.find("hello") == 0:
    print("$0")
elif reply.find("h") == 0 and "hello" not in reply.split():
    print("$20")
else:
    print("$100")
