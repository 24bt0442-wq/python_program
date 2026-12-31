#type 1- no parameter no return
def greet():
    print("Hello")

for i in range(5):
    greet()

#type 2 - parameter no return
def groot(name): #parameter
    print("Hello, " , name)

#for i in range(5):
groot("astha")#argument
groot("khushi")

#type 3 - no parameter but return
def add():
    a = 10
    b = 20 
    return a + b
result = add()
print("Addition = ", result)

#type 4 - parameter return
def sum(a , b):
    total = a + b
    return total
result = sum(10 , 20)
print(result)