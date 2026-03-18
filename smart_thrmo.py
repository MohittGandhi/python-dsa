device_status = "active"
temperature = 39
if device_status == "active":
    if temperature >35:
        print("high temperature alert!")
elif device_status=="offline":
    print("temperature is normal")
else:
    print("device is offline")
