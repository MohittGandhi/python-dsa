ingredients = ["Water","Milk","Tea leaves"]
ingredients.append("Sugar")
print(f"Ingredients to make a chai are \n {ingredients}")
ingredients.remove("Water")
print(f"Ingredients to make a chai are \n {ingredients}")
spice_ing = ["Cardimom","Ginger"]
chai_ing = ["milk","water","black tea"]
chai_ing.extend(spice_ing)
print(f"all ing to make chai are {chai_ing}")
chai_ing.insert(3,"chai masala")
print(f"all ing to make chai are {chai_ing}")
removed_element = chai_ing.pop()
print(f"removed element from chai is {removed_element}\n new list is\n {chai_ing}")
chai_ing.reverse()
print(f"all ing to make chai are {chai_ing}")
chai_ing.sort()
print(f"all ing to make chai are {chai_ing}")
items = ["blacktea","water"]
frequency = items * 3
print(f"items frequency in the list are{frequency}")

ing = bytearray(b"CINAMON")
print(ing)
ingr = ing.replace(b"CINA",b"CARD")
print(ingr)