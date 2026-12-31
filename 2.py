#integer number
a=int(input("enter first integer(a):"))
b=int(input("enter second integer(b):"))
if(a > b):
    print(a)
else:
    print(b)


ctc=float(input("enter ctc:"))
attn=float(input ("enter  attendance:"))
print(ctc)
print(attn)


#sum of num
num1 = int(input("enter first number :"))
num2 = float(input("enter second number:"))
sum = num1 + num2
print("The total is:", sum)

#placement
ctc = float(input("enter your ctc:"))
attn = float(input("enter your attendence:"))
if(attn < 75 and ctc > 0):
    print("you are eligible")
elif(attn < 75 or ctc <= 0):
    print("wait, another opportunity will come")
else:
    print("work hard and study well")