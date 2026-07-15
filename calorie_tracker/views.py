from django.shortcuts import render,redirect,get_object_or_404
from . models import Food
from . forms import FoodForm

# Create your views here.

def index(request):
    all_foods = Food.objects.all()
    return render(request, "index.html",{'foods':all_foods})

def add_food(request):
    if request.method == "POST":
        form = FoodForm(request.POST)
        if form.is_valid():
            food = form.save()
            return redirect("index")
        
    else:
        form = FoodForm()
        return render(request,'add_food.html',{'form':form})
    

def delete_food(request,pk):
     product = get_object_or_404(Food,pk=pk)

     if request.method == "POST":
         product.delete()
         return redirect("index")
    

     return render(request,'delete_food.html',{
         'product':product
     })




def update_food(request,pk):
    product = get_object_or_404(Food,pk=pk)

    if request.method == "POST":
        form = FoodForm(request.POST,instance=product)

        if form.is_valid():
            form.save()
            return redirect("index")
        
    else:
        form = FoodForm(instance=product)

    return render(request, "update_food.html",{
        "form":form,
        "product":product
    })  



def total_calories(request):
    calories_total = Food.objects.count()

    context = {
        'calories_total':calories_total
    }

    return render(request,'index.html',context)





