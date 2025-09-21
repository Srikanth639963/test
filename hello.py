import sys
a=int(sys.argv[1])
operator=sys.argv[2]
b=int(sys.argv[3])
def add(a,b):
    return a + b
def sub(a,b):
    return a-b
if (operator == "add"):
    print(add(a,b))
elif operator == "sub":
    print(sub(a,b))

