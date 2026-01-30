from django.contrib.auth.models import AbstractUser
from django.db import models
from django.db.models import DateTimeField
from phonenumber_field.modelfields import PhoneNumberField

class UserProfile(AbstractUser):
    phone_number = PhoneNumberField(null=True, blank=True)
    ROLE_CHOICES = (
        ('guest', 'guest'),
        ('host', 'host'),
        ('moderator', 'moderator'),
    )
    role = models.CharField(max_length=15, choices=ROLE_CHOICES, default='guest')
    avatar = models.ImageField(upload_to='avatar/', null=True, blank=True)


    def __str__(self):
        return f'{self.first_name} {self.last_name}'

class Country(models.Model):
    country_name = models.CharField(max_length=100)

    def __str__(self):
        return self.country_name


class City(models.Model):
    country = models.ForeignKey(Country,on_delete=models.CASCADE, null=True, blank=True, related_name='cities')
    city_name = models.CharField(max_length=64)
    city_image = models.ImageField(upload_to='city_image/', null=True, blank=True)

    def __str__(self):
        return self.city_name


class Rule(models.Model):
    rule_name = models.CharField(max_length=64)
    rule_image = models.ImageField(upload_to='rule_image/', null=True, blank=True)

    def __str__(self):
        return self.rule_name


class Property(models.Model):
    title = models.CharField(max_length=150)
    description = models.TextField()
    price_per_night = models.DecimalField(max_digits=10, decimal_places=2)
    city = models.ForeignKey(City, on_delete=models.CASCADE, related_name='city_properties')
    address = models.CharField(max_length=64)
    PROPERTY_TYPE_CHOICES = (
        ('apartment', 'apartment'),
        ('house', 'house'),
        ('studio', 'studio'),
    )
    property_type = models.CharField(max_length=25, choices=PROPERTY_TYPE_CHOICES)
    rules = models.ManyToManyField(Rule, related_name='rule_properties')
    max_guests = models.PositiveIntegerField()
    owner = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='owner_properties')
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title



class PropertyImage(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='photos')
    property_image = models.ImageField(upload_to='property_image/', null=True, blank=True)




class Booking(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='pro_bookings')
    guest = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='guest_booking')
    check_in = models.DateField()
    check_out = models.DateField()
    STATUS_CHOICES = (
       ('pending', 'pending'),
       ('approved', 'approved'),
       ('rejected', 'rejected'),
       ('cancelled', 'cancelled'),
    )
    status = models.CharField(max_length=32, choices=STATUS_CHOICES)
    created_date = DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.property.title


class Review(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='pro_review')
    guest = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='guest_review')
    rating = models.PositiveSmallIntegerField(choices=[(i, str(i)) for i in range(1,6)],
                                              null=True, blank=True)
    comment = models.TextField(null=True, blank=True)
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.rating}'