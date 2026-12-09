#first practical
def welcome():
    print("welcome to python cybersecurity")

welcome()
welcome()
welcome()

#sec practical
def greet_user(name):
    print("welcome",name)

greet_user("CHIRAG")
greet_user("VIJAY")
greet_user("PRIT")

#therd practical
def ip_checker(ip):
    blocked_ips = [
    "192.168.1.10",
    "10.0.0.5",
    "172.16.0.10"
]

    if ip in blocked_ips:
        print("ALERT: block ip is detected" , ip)

    else :
        print("login successful")

    # print("")

ip_checker(input("enter ip add : "))