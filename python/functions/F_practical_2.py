# #pracitcal 1
# def calculet_number(a,b):
#     return(a+b)
# a = calculet_number(5,5)
# print(a)

# #practical 2
# def check_ip(ip):
#     block_ip = ["192.168.1.10"]

#     if ip in block_ip:
#         return "block"

#     else :
#         return "allow"

# login_ip_address = check_ip(input("enter ip address: "))

# if login_ip_address == "block":
#     print("ALER: ip has been blocked")

# else :
#     print("ip is allowed")


#practical 3
password = "chirag"
login_attempt=0

def login_checker():
    user_input = input("Enter you password: ")
    
    while login_attempt < 5:
        if user_input == password:
            print("Login Successful")
            break
        
    else : 
        login_attempt =+1
        print("ALER: invalid password pls try again !!")
    

# #practical3

# def login_checker(login):

#     if login >= 5:
#         return"Account Locked"

#     elif login == 4 | login == 3:
#         return"waring"

#     else :
#         return"login allow"
        
# print(login_checker(1))
