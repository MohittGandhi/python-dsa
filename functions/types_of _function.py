def pure_chai(cups):
    return cups * 10

total_chai = 0

def impure_chai(cups):
    global total_chai
    total_chai +=cups
    return total_chai
print(pure_chai(10))
print(impure_chai(3))


#recurcive function
#for eg to write no form n to 0 in reverse how should i do it recurcively
def count_num(n):
    print(n)
    if n == 0:
        return "end"
    return count_num(n-1)

print(count_num(4))



