def cube(number):
    return number*number*number
def bt(number):
    if number % 3 == 0:
        return cube(number)
    else:
        return False
    

print(bt(6))
print(bt(5))
print(bt(9))
