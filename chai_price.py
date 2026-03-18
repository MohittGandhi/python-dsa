cup_size = input("Enter your Chai Cup Size?").lower()
cup_rate = 0
if cup_size == "small":
    cup_rate = 10
    print(f"small cup size rate is\n{cup_rate}")
elif cup_size == "medium":
    cup_rate = 15
    print(f"medium cup size rate is\n{cup_rate}")
elif cup_size == "large":
    cup_rate = 20
    print(f"Large cup size rate is\n{cup_rate}")
else:
    print(f"unknown cup size")
    