chai_order = {"type":"Ginger Tea","Size":"Medium","Sugar": 1}

print(chai_order)

print(f"is there any sugar in chai?\n{"Sugar" in chai_order}")

print(f"{chai_order.keys()},\n{chai_order.values()},\n{chai_order.items()}")

extra_spices = {"Cardimom":"Crushed","Ginger":"Sliced"}
chai_order.update(extra_spices)
print(chai_order)
last_item = chai_order.popitem()
print(f"{last_item},\n{chai_order}")

customer  = chai_order.get("customer Note","No note")
print(customer)
print()
