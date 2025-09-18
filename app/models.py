# from django.db import models
# from django.contrib.auth.models import User


# class Car(models.Model):
#     make = models.CharField(max_length=100)
#     model = models.CharField(max_length=100)
#     year = models.IntegerField()
    
# class WatchlistItem(models.Model):
#     user = models.ForeignKey(User, on_delete=models.CASCADE)
#     car = models.ForeignKey(Car, on_delete=models.CASCADE)

# class TestDrive(models.Model):
#     user = models.ForeignKey(User, on_delete=models.CASCADE)
#     car = models.ForeignKey(Car, on_delete=models.CASCADE)
#     date = models.DateField()
# class ContactForm(models.Model):
#     name = models.CharField(max_length=100)
#     email = models.EmailField()
#     message = models.TextField()
# class Review(models.Model):
#     user = models.ForeignKey(User, on_delete=models.CASCADE)
#     car = models.ForeignKey(Car, on_delete=models.CASCADE)
#     rating = models.IntegerField()
#     comment = models.TextField()
#     date_posted = models.DateTimeField(auto_now_add=True)
# class ECar(models.Model):
#     make = models.CharField(max_length=100)
#     model = models.CharField(max_length=100)
#     year = models.IntegerField()
#     photo = models.ImageField(upload_to='car/', null=True)
    
#     # New fields
#     battery_capacity = models.FloatField(help_text="Battery capacity in kWh")
#     range = models.FloatField(help_text="Range in miles")
#     horsepower = models.IntegerField(help_text="Horsepower in HP")
#     transmission = models.CharField(max_length=50, help_text="Transmission type")
#     dimensions = models.CharField(max_length=100, help_text="Dimensions (e.g., LxWxH in inches)")
#     weight = models.FloatField(help_text="Weight in lbs")
#     seating_capacity = models.IntegerField(help_text="Seating capacity in seats")
#     drive_type = models.CharField(max_length=50, help_text="Drive type (e.g., AWD, FWD, RWD)")

#     def __str__(self):
#         return f"{self.make} {self.model} ({self.year})"


#         return f"{self.year} {self.make} {self.model} {self.photo}"

# class Wallet(models.Model):
#     user = models.OneToOneField(User, on_delete=models.CASCADE)
#     balance = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)

#     def __str__(self):
#         return f'{self.user.username}\'s Wallet - Balance: ${self.balance}'

#     def add_funds(self, amount):
#         if amount <= 0:
#             raise ValidationError('Amount must be positive.')
#         self.balance += amount
#         self.save()

#     def deduct_funds(self, amount):
#         if amount <= 0:
#             raise ValidationError('Amount must be positive.')
#         if self.balance < amount:
#             raise ValidationError('Insufficient funds.')
#         self.balance -= amount
#         self.save()
# class Transaction(models.Model):
#     wallet = models.ForeignKey(Wallet, on_delete=models.CASCADE)
#     amount = models.DecimalField(max_digits=10, decimal_places=2)
#     description = models.CharField(max_length=255)
#     created_at = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         return f'Transaction: ${self.amount} - {self.description}'        

# class ChargingStation(models.Model):
#        station_id = models.CharField(max_length=255)
#        location = models.CharField(max_length=255)
#        status = models.CharField(max_length=50, default="Available")
#        last_heartbeat = models.DateTimeField(auto_now=True)

# class ChargingSession(models.Model):
#        station = models.ForeignKey(ChargingStation, on_delete=models.CASCADE)
#        session_id = models.CharField(max_length=255)
#        start_time = models.DateTimeField()
#        end_time = models.DateTimeField(null=True, blank=True)
#        energy_consumed = models.FloatField(default=0)
from django.core.exceptions import ValidationError
from django.db import models
from django.contrib.auth.models import User

class Car(models.Model):
    make = models.CharField(max_length=100)
    model = models.CharField(max_length=100)
    year = models.IntegerField()

class WatchlistItem(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    car = models.ForeignKey(Car, on_delete=models.CASCADE)

class TestDrive(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    car = models.ForeignKey(Car, on_delete=models.CASCADE)
    date = models.DateField()

class ContactForm(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()

class Review(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    car = models.ForeignKey(Car, on_delete=models.CASCADE)
    rating = models.IntegerField()
    comment = models.TextField()
    date_posted = models.DateTimeField(auto_now_add=True)

class ECar(models.Model):
    make = models.CharField(max_length=100)
    model = models.CharField(max_length=100)
    year = models.IntegerField()
    photo = models.ImageField(upload_to='car/', null=True)

    # EV-Specific Fields
    battery_capacity = models.FloatField(help_text="Battery capacity in kWh", default=0)
    range = models.FloatField(help_text="Range in miles", default=0)
    horsepower = models.IntegerField(help_text="Horsepower in HP", default=0)
    transmission = models.CharField(max_length=50, help_text="Transmission type", default="Automatic")
    dimensions = models.CharField(max_length=100, help_text="Dimensions (LxWxH in inches)", default="Unknown")
    weight = models.FloatField(help_text="Weight in lbs", default=0)
    seating_capacity = models.IntegerField(help_text="Seating capacity", default=4)
    drive_type = models.CharField(max_length=50, help_text="Drive type (AWD, FWD, RWD)", default="FWD")

    def __str__(self):
        return f"{self.make} {self.model} ({self.year})"

class Wallet(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    balance = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)

    def __str__(self):
        return f"{self.user.username}'s Wallet - Balance: ${self.balance}"

    def add_funds(self, amount):
        if amount <= 0:
            raise ValueError('Amount must be positive.')
        self.balance += amount
        self.save()

    def deduct_funds(self, amount):
        if amount <= 0:
            raise ValueError('Amount must be positive.')
        if self.balance < amount:
            raise ValueError('Insufficient funds.')
        self.balance -= amount
        self.save()

class Transaction(models.Model):
    wallet = models.ForeignKey(Wallet, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Transaction: ${self.amount} - {self.description}'

class ChargingStation(models.Model):
    station_id = models.CharField(max_length=255, unique=True)
    location = models.CharField(max_length=255)
    status = models.CharField(max_length=50, default="Available")
    last_heartbeat = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Station {self.station_id} - {self.location} ({self.status})"

class ChargingSession(models.Model):
    station = models.ForeignKey(ChargingStation, on_delete=models.CASCADE)
    session_id = models.CharField(max_length=255, unique=True)
    start_time = models.DateTimeField()
    end_time = models.DateTimeField(null=True, blank=True)
    energy_consumed = models.FloatField(default=0)

    def __str__(self):
        return f"Session {self.session_id} - {self.station.station_id}"

# OCPP Log Model

class ChargeStation(models.Model):
    name = models.CharField(max_length=200)
    location = models.TextField()
    latitude = models.FloatField()
    longitude = models.FloatField()
    

    def __str__(self):
        return self.name