total_number = 0 ;
def addnum():
    global total_number 
    num = float(input("add new number: "))
    total_number += num
    user = input("continue or stop ?").lower()
    return user 

def display(): 
    while True :
        user = addnum()
        if user == "stop":
            break
    print("total is " , total_number)

def main():
    display()

main()
