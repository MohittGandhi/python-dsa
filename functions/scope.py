def chai_passer():
    chai_order = "lemon" #local scope
    print(f"order: {chai_order}")

    
def chai_counter():
    chai_order = "lemon" #enclosing scope
    print(f"order: {chai_order}")
    def print_order():
        chai_order = "ginger"
        print("Inner:",chai_order)
    print_order()
    print("outer: ",chai_order)

chai_order = "ginger" #global
chai_passer()
chai_counter()
print(f"order: {chai_order}")