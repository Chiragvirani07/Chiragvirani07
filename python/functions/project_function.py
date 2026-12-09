# start
# create a one function 
# take a input a username or password 
# authenticate username or password 
# create a var that store a failed login attempt 
# if authentication is fail increse 1
# else give a deshboard 
#end

def check_username(username):
    if username == "hacker" :
        return True
    return False


def check_passwd(passwd):
    if len(passwd) <8 :
        if passwd == "12345678":
            return False

    return True

# run = check_username(input("Enter your username : "))

# run_p = check_passwd(input("Enter the password : "))


# print(run)
# print(run_p)

def login_check_system(attemp=0):
    while attemp >=3:
        print("Account is locked")
        return

    