class User:
    def __init__(self):
        # Private variables
        self.__user_name = None
        self.__pwd = None

    # Setter method
    def set_user(self, user_name, pwd):
        self.__user_name = user_name
        self.__pwd = pwd

    # Getter method (only returns username)
    def get_user(self):
        return self.__user_name

    # Register method
    def register(self):
        print("Registering user:", self.__user_name)

    # Login method
    def login(self):
        print("Logging in:", self.__user_name)


# Creating object
u1 = User()

# Setting user details
u1.set_user("john", "12345")

# Calling methods
u1.register()
u1.login()


# Parent Class
class User:
    def register(self):
        print("User Registered")

    def login(self):
        print("User Logged In")


# Child Class 1
class Student(User):
    def student_greet(self):
        print("Hello Student")


# Child Class 2
class Faculty(User):
    def faculty_greet(self):
        print("Hello Faculty")


# Multilevel Inheritance (Faculty → TempFaculty)
class TempFaculty(Faculty):
    def tempFaculty_greet(self):
        print("Hello Temp Faculty")


# 🔹 Creating Objects

print("---- Student Object ----")
s = Student()
s.register()          # Parent method
s.login()             # Parent method
s.student_greet()     # Child method

print("\n---- Faculty Object ----")
f = Faculty()
f.register()          # Parent method
f.login()             # Parent method
f.faculty_greet()     # Child method

print("\n---- TempFaculty Object ----")
t = TempFaculty()
t.register()          # Parent method (from User)
t.login()             # Parent method (from User)
t.faculty_greet()     # Parent method (from Faculty)
t.tempFaculty_greet() # Child method


# ❌ Parent cannot access child methods
print("\n---- Parent Object ----")
u = User()
u.register()
u.login()

# u.student_greet()  ❌ ERROR
# u.faculty_greet()  ❌ ERROR