# Checking identity with is. X is int, X is float, x is y , x is not y
print("======== Identity ========")
print("")
Is_Int= int(input("Write a random number here: "))

if type(Is_Int) is int:
    print("is your number an integer?")
    print("True")
else:
    print("is your number an integer?")
    print("False")

Is_Float= float(input("Write random decimal here: "))
if type(Is_Float) is float:
    print("is your number a float?")
    print("True")
else:
    print("is your number an integer?")
    print("False")

x= input("Random word: ")
y= input("Same word: ")
if x is not y:
    print("Both aren't one thing ")
else:
    print("Both are same")