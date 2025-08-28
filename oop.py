# Parent Class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def device_info(self):
        return f"{self.brand} {self.model}"


# Child Class (inherits from Device)
class Smartphone(Device):
    def __init__(self, brand, model, os, storage):
        # Call parent constructor
        super().__init__(brand, model)
        self.os = os
        self.storage = storage
        self.battery = 100  # default battery %

    # Method to display details
    def phone_info(self):
        return f"{self.device_info()} | OS: {self.os}, Storage: {self.storage}GB, Battery: {self.battery}%"

    # Method to simulate using the phone
    def use_phone(self, hours):
        self.battery -= hours * 10
        if self.battery < 0:
            self.battery = 0
        return f"After {hours} hours of use, battery is {self.battery}%"

    # Encapsulation: charging the phone
    def charge(self):
        self.battery = 100
        return "Phone fully charged!"


# Create objects
phone1 = Smartphone("Samsung", "Galaxy S23", "Android", 256)
phone2 = Smartphone("Apple", "iPhone 14", "iOS", 128)

print(phone1.phone_info())
print(phone1.use_phone(3))
print(phone1.charge())
print(phone2.phone_info())
