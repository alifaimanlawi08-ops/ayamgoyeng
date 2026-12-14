#programmer's name : Alif 
'''  problem description :A function must be created to lets a user  login into an
ATM using a PIN by etleast 3 chances'''

def login (PIN):
    for i in range(3):
        PIN=1234
        password =int(input("Enter PIN:"))
        if password == PIN:
            print ("Access granted")
        else:
            print ("Wrong PIN")
            password = int(input("Enter PIN:"))

    print("Account locked")

login(1234)



