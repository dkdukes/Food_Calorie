from django.db import models

# Create your models here.

class Food(models.Model):
    food_item = models.CharField(max_length=50)
    calorie_count = models.FloatField()

    def __str__(self):
        return self.food_item
    
    
