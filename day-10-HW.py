from abc import ABC, abstractmethod


class User(ABC):
    def __init__(self, name: str, account_year: int):
        self.name = name
        self.account_year = account_year

 
    def account_age(self) -> int:
        current_year = 2025
        return current_year - self.account_year

   
    @abstractmethod
    def get_role(self) -> str:
        pass


class Admin(User):
    def get_role(self) -> str:
        return "Admin"

    def __str__(self):
        return f"Admin User: {self.name}, Account Age: {self.account_age()} years"



class Guest(User):
    def get_role(self) -> str:
        return "Guest"

    def __str__(self):
        return f"Guest User: {self.name}, Account Age: {self.account_age()} years"



admin1 = Admin("Alice", 2020)
guest1 = Guest("Bob", 2023)


print("Role:", admin1.get_role())
print("Account Age:", admin1.account_age())
print(admin1)

print("Role:", guest1.get_role())
print("Account Age:", guest1.account_age())
print(guest1)
