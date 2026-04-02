# Parent Class
class User:
    def greet(self):
        print("Welcome User")


# Child Class - Student
class Student(User):
    def greet(self):   # Overriding parent method
        print("Welcome Student")


# Child Class - Faculty
class Faculty(User):
    def greet(self):   # Overriding parent method
        print("Welcome Faculty")


# 🔹 Creating Objects
u = User()
s = Student()
f = Faculty()

# Calling greet()
u.greet()   # Parent method
s.greet()   # Overridden method
f.greet()   # Overridden method

class User:
    
    def register(self):
        print("registered")
        return self

    def login(self):
        print("logined")
        return self

    def greet(self):
        print("enjoy everyone")
        return self


# Creating object
user = User()

# Method Chaining
user.login().greet().register()

class User:
    users_count = 0   # Class variable

    def __init__(self, username, password):
        # Encapsulation (private variables)
        self.__username = username
        self.__password = password

        User.users_count += 1  # Increment user count

    # Getter (hide password)
    def get_user(self):
        return self.__username

    # Method Chaining methods
    def login(self):
        print(f"{self.__username} logined")
        return self

    def register(self):
        print(f"{self.__username} registered")
        return self

    def greet(self):
        print("Welcome User")
        return self


# Child Class - Student
class Student(User):
    def greet(self):   # Method Overriding
        print("Welcome Student")
        return self


# Child Class - Faculty
class Faculty(User):
    def greet(self):   # Method Overriding
        print("Welcome Faculty")
        return self


# 🔹 Creating Objects
s1 = Student("john", "123")
f1 = Faculty("admin", "456")

# 🔹 Method Chaining
print("---- Student ----")
s1.login().greet().register()

print("\n---- Faculty ----")
f1.login().greet().register()

# 🔹 Accessing Encapsulation
print("\nUsernames:")
print(s1.get_user())
print(f1.get_user())

# 🔹 Class Variable
print("\nTotal Users Created:", User.users_count)