# Parent class
class Smartphone:
    def __init__(self, brand, model, battery_life):
        self.brand = brand
        self.model = model
        self.battery_life = battery_life  # in hours

    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number}...")

    def charge(self, hours):
        self.battery_life += hours
        print(f"Charged for {hours} hours. Battery life is now {self.battery_life} hours.")


# Child class (inheritance)
class CameraPhone(Smartphone):
    def __init__(self, brand, model, battery_life, camera_quality):
        super().__init__(brand, model, battery_life)  # initialize parent attributes
        self.camera_quality = camera_quality  # in megapixels

    def take_photo(self):
        print(f"{self.brand} {self.model} takes a photo with {self.camera_quality}MP quality.")


# Creating objects
phone1 = Smartphone("Samsung", "Galaxy S23", 12)
phone2 = CameraPhone("Apple", "iPhone 15", 10, 48)

# Using methods
phone1.call("071-845-7890")
phone1.charge(2)

phone2.call("072-654-3210")
phone2.take_photo()
phone2.charge(3)