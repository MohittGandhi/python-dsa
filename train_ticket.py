seat_type = input("enter your seat type").lower()

match seat_type:
    case "sleeper":
        print(f"non ac beds for sleeping in long journey")
    case "ac":
        print(f"ac coach comfertable journey with premium beds for long journey")
    case "general":
        print(f"normal coach with seating chair full of biharis and bengalis")
    case "luxury":
        print(f"comfy with tv and personal cabing.")
    case _:
        print("invalid seat type")
         