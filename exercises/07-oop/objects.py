# Exercise: Create Objects


# CREATE a class named 'Car'
class Car:
    # ADD brand and model attributes
    def __init__(self, brand: str, model: str) -> None:
        self.brand = brand
        self.model = model

    def describe(self) -> str:
        return f"{self.brand} {self.model}"


# CREATE at least two objects
car1 = Car("Toyota", "Corolla")
car2 = Car("Honda", "Civic")
car3 = Car("Hyundai", "Tucson")

# DISPLAY the information of each object
cars = [car1, car2, car3]
for car in cars:
    print(f"Car: {car.describe()}")