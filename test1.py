print("average of three numbers finder")
try:
    no1=int(input("enter first number: "))
    no2=int(input("enter second number: "))
    no3=int(input("enter third number: "))
    avg= no1 + no2 + no3 / 3
    print("the average of these three numbers is: ", avg)
except ValueError:
    print("only enter numbers")
