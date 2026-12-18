from django.db import models
from django.core.validators import MinValueValidator
from django.utils import timezone

# Create your models here.

class MembershipType(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    duration = models.PositiveIntegerField(
        help_text="Duration in months",
        validators=[MinValueValidator(1)],
    )

    class Meta:
        ordering = ['price', 'name']

    def __str__(self):
        return self.name
    
class Gym(models.Model):
    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    city = models.CharField(max_length=100)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=30, blank=True)
    joined_on = models.DateField(default=timezone.localdate)
    membership_type = models.ForeignKey(
        'MembershipType',
        on_delete=models.PROTECT,
        related_name='members',
    )

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name