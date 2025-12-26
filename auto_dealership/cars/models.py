from django.db import models

# Варианты выбора для полей
BODY_TYPE_CHOICES = [
    ('sedan', 'Седан'),
    ('hatchback', 'Хэтчбек'),
    ('suv', 'Внедорожник'),
    ('coupe', 'Купе'),
    ('minivan', 'Минивэн'),
]

DRIVE_UNIT_CHOICES = [
    ('fwd', 'Передний'),
    ('rwd', 'Задний'),
    ('awd', 'Полный'),
]

GEARBOX_CHOICES = [
    ('manual', 'Механическая'),
    ('automatic', 'Автоматическая'),
    ('robot', 'Робот'),
    ('variator', 'Вариатор'),
]

FUEL_TYPE_CHOICES = [
    ('gasoline', 'Бензин'),
    ('diesel', 'Дизель'),
    ('electric', 'Электро'),
    ('hybrid', 'Гибрид'),
]

class Client(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)

    def __str__(self):
        return self.name

class Car(models.Model):
    model = models.CharField(max_length=100)
    year = models.IntegerField()
    color = models.CharField(max_length=50)
    mileage = models.IntegerField()  # в км
    volume = models.DecimalField(max_digits=3, decimal_places=1)  # в литрах
    body_type = models.CharField(max_length=20, choices=BODY_TYPE_CHOICES)
    drive_unit = models.CharField(max_length=10, choices=DRIVE_UNIT_CHOICES)
    gearbox = models.CharField(max_length=20, choices=GEARBOX_CHOICES)
    fuel_type = models.CharField(max_length=20, choices=FUEL_TYPE_CHOICES)
    price = models.DecimalField(max_digits=10, decimal_places=2)  # в рублях
    image = models.ImageField(upload_to='cars/', blank=True, null=True)

    def __str__(self):
        return f"{self.model} ({self.year})"

class Sale(models.Model):
    client = models.ForeignKey(Client, on_delete=models.CASCADE)
    car = models.ForeignKey(Car, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Продажа {self.car.model} клиенту {self.client.name}"
