# single

# class Parent:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#
#     def show(self):
#         print(f'{self.name} {self.age}')
#
# class Child(Parent):
#     def __init__(self, name, age,phone):
#         super().__init__(name, age)
#         self.phone = phone
#
# s1=Child("ali",23,2222)
# s1.show()

# multiple
class Parent:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def show(self):
        print(f'{self.name} {self.age}')

class Child(Parent):
    def __init__(self, name, age,phone):
        super().__init__(name, age)
        self.phone = phone

s1=Child("ali",23,2222)
s1.show()