flavours = ["Green","out of stock","black","discontinued","mint","ginger"]

for flavour in flavours:
    if flavour == "out of stock":
        continue
    if flavour == "discontinued":
        break
    print(f"{flavour} chai are there  ")

print("out of loop")