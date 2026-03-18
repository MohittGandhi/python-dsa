essential_spices = {"cardamom","ginger","cinnamon"}
optional_spices = {"cloves","ginger","black pepper"}

all_spices = essential_spices | optional_spices
print(all_spices)

common_spices = essential_spices & optional_spices
print(common_spices)

only_essential_spices = essential_spices - optional_spices
print(only_essential_spices)

print(f"is there any cloves in optional spices\n{"cloves" in optional_spices}")
print(f"is there any cloves in essential spices\n{"cloves" in essential_spices}")
