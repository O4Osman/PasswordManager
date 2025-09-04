""" Simple Password Manager """

from cryptography.fernet import Fernet


# Load the key
def load_key():
    file = open('key.key', 'rb')
    key = file.read()
    file.close()
    return key

# Initialize Fernet instance
key = load_key()
fer = Fernet(key)

# Uncomment the following line to generate a new key
# def write_key():
#     key = Fernet.generate_key()
#     with open('key.key', 'wb') as key_file:
#         key_file.write(key)


# View existing usernames and passwords
def view():
    with open('passwords.txt', 'r') as f:
        for line in f.readlines():
            data = line.rstrip()
            user, passw = data.split('|')
            print('User:', user, '| Password:', fer.decrypt(passw.encode()).decode())


# Add a new username and password
def add():
    name = input('Account Name: ')
    pwd = input('Password: ')

    with open('passwords.txt', 'a') as f:
        f.write(name + '|' + fer.encrypt(pwd.encode()).decode() + '\n')


# Main loop
while True:

    # Ask user for mode
    mode = input('Would you like to add a new password or view existing ones (view, add), press q to quit? ').lower()

    if mode == 'q':
        break
    if mode == 'view':
        view()
    elif mode == 'add':
        add()
    else:
        print('Invalid mode.')
        continue
