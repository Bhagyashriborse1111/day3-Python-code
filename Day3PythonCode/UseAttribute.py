class Car:
    def __init__(self, brand, year):
        self.brand = brand
        self.year = year

    def __str__(self):
        return f"{self.brand} ({self.year})"



my_car = Car("Toyota", 2020)
print(my_car.brand)  
print(my_car.year)  
print(my_car)     