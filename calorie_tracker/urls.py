from django.urls import path
from . import views


urlpatterns = [
    path('',views.index,name="index"),
    path('add_food/',views.add_food,name="add_food"),
    path('update_food/<int:pk>/update/',views.update_food,name="update-food"),
    path('delete_food/<int:pk>/delete/',views.delete_food,name="delete-food")
]