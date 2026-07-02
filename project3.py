import random
import string 

def PassLength() :
    leng = int(input("enter the length of your password: "))
    return leng

def PassGen(leng) :
    password=""
    for i in range(leng) :
        password+= random.choice(
            string.punctuation + string.ascii_letters + string.digits
        )
    return password

def main() :
    leng = PassLength()
    password = PassGen(leng)
    print("your password is successfully generated: ",password)

main()

