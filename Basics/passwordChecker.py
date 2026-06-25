#Gives Length of password

username = input("Enter username: ");
password = input("Enter password: ");

print(f'{username} your password is {'*' * len(password)} and is {len(password)} letters long');

