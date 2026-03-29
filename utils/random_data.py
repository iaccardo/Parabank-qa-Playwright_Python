import uuid
import random
import string


# ------------------------------------------------
# username 
# ------------------------------------------------
def random_username():

    unique_id = uuid.uuid4().hex[:12]
    return f"user_{unique_id}"


# ------------------------------------------------
# random password 
# ------------------------------------------------
def random_password(length=10):

    characters = string.ascii_letters + string.digits

    password = "".join(random.choice(characters) for _ in range(length))

    return f"Pass{password}!"


# ------------------------------------------------
# random first name 
# ------------------------------------------------
def random_first_name():

    names = [
        "James",
        "Laura",
        "Paul",
        "Anna",
        "Lia",
        "Mark",
        "Stephen"
    ]

    return random.choice(names)


# ------------------------------------------------
# random surname
# ------------------------------------------------
def random_last_name():

    names = [
        "Test",
        "TestTest",
        "Doe",
        "Doe1",
        "Doe2",
        "Romano",
        "McCarthy"
    ]

    return random.choice(names)


# ------------------------------------------------
# generate user
# ------------------------------------------------
def generate_user():

    return {
        "first_name": random_first_name(),
        "last_name": random_last_name(),
        "username": random_username(),
        "password": random_password()
    }
    
