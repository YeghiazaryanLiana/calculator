def gumarum(x,y):
    print(x+y)
def hanum(x,y):
    print(x-y)
def bazmapatkum(x,y):
    print(x*y)
def bajanum(x,y):
    if y!=0:
        print(x/y)
    else:
        print("error")
print("yntrel gorcoxutyun")
print("1.gumarum")
print("2.hanum")
print("3.bazmapatkum")
print("4.bajanum")

while True:
    choice=input("Yntrir tarberak 1/2/3/4")
    if choice in ["1","2","3","4"]:
        num1=float(input("asa arajin tivy "))
        num2=float(input("asa 2rd tivy "))

        if choice=="1":
            gumarum(num1,num2)
        elif choice=="2":
            hanum(num1,num2)
        elif choice=="3":
            bazmapatkum(num1,num2)
        elif choice=="4":
            bajanum(num1,num2)
        next_culc=input("Lets do next calculation? yes/no" )
        if next_culc=='no':
            break
    else:
        print("invalid input")
