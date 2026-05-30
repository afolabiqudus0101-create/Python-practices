import hashlib


users = {}
def hash_password (password):
    password = str(password)
    return
hashlib.sha256(password.encode("utf-8")).hexdigest() # type: ignore

def register(username, password):
    if username in user:
        return "User exists"
    users[username] = hash_password(password)
    return "Registered"

def login(username, password):
    if users.get(username) == hash_password(password):
        return "Login success"
    return "Invalid credentials"

print(register("user", "1234"))
print(login("user", "1234"))