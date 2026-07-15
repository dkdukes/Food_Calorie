from django import forms
from . models import Food

class FoodForm(forms.ModelForm):
    class Meta:
        model = Food
        fields = [
            'food_item',
            'calorie_count'
        ]