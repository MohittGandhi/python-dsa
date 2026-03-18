def make_chai(tea,milk,sugar):
    print(tea,milk,sugar)

make_chai("darjeeling","yes","low")#positional
make_chai(tea="green",sugar="medium", milk="no") #keywords

#kwargs args

def special_chai(*ingredients, **extras):
    print("ingredients", ingredients)
    print("extras",extras)

special_chai("cinamon","cardmomm",sweetner = "honey",foam ="yes")
