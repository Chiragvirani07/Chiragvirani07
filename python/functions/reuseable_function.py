# block_ips =["192.168.1.5","1.1.1.1"]

# def ip_checker(ip):
#     if ip in block_ips:
#         return "block"
#     else:
#         return "allow"


# print(ip_checker(input(str("Enter ip address : "))))


def password_checker(passwd):
    if len(passwd) < 8:
        return "password is weak"
    return "valid lenght"

print(password_checker(input(str("Enter the password : "))))