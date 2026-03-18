def make_chai():
    #return "here is my chai"
    print("here is my chai")
return_value = make_chai()
print(return_value)

def idle_chai():
    pass

print(idle_chai())


def sold_cups():
    return 120

total = sold_cups()

print(total)

def chai_status(cup_left):
    if cup_left ==0:
        return "sorry no cups no chai"
    return "chai and cups are enough to serve customers"

print(chai_status(0))
print(chai_status(20))