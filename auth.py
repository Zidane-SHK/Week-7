import bcrypt
import os
USER_DATA_FILE = "users.txt"

'''
user = input('Provide a password: ')
def hash_password(text):
    userpass = text
    bytes = text.encode('utf-8')
    salt = bcrypt.gensalt()
    hash = bcrypt.hashpw(bytes, salt)
    with open('User-data.txt', 'w') as f:
        f.write(userpass)
    return print(hash)
hash_password(user)
'''
user = input('Provide a password: ')
def hash_password(text): 
    bytes = text.encode('utf-8')
    salt = bcrypt.gensalt()
    hash = bcrypt.hashpw(bytes, salt)
    userpass = hash.decode('utf-8')
    with open('User-data.txt', 'w') as f:
        f.write(userpass)
    return(hash)
hash_password(user)


with open('User-data.txt', 'r') as f:
    data = f.read()
#print(data)

def verify_password(text: str) -> bool:
    with open('User-data.txt', 'r') as f:
        stored = f.read().strip()
        if not stored:
            print('Password was not stored')
        else:
            plain = text.encode('utf-8')
            hash = stored.encode('utf-8')
            verify = bcrypt.checkpw(plain, hash)
            return verify
result = verify_password(user)
print(result)

hashed = hash_password(user)
print(f"Original password: {user}")
print(f"Hashed password: {hashed}")
print(f"Hash length: {len(hashed)} characters")


def register_user(username, password):
    with open('users.txt', 'r') as f:
        for line in f:
            line  = line.strip()
            localhash = hash_password(password)
            entry = (f'{username}, {localhash}')
            with open('users.txt', 'a') as f_append:
                f_append.write(entry)
        if username in 'users.txt':
            return (False, 'User name is taken. Try again.')
username_input = input('Enter a Username: ')
password_input = input('Enter Password: ')
hashedpass = register_user(username_input, password_input)
hashedpass
