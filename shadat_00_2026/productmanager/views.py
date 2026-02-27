from django.shortcuts import render, redirect 
from .models import *
from django.contrib.auth import authenticate, login, logout 
from .forms import * 

# Create your views here.

def register_page(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        full_name = request.POST.get('full_name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        role = request.POST.get('role')

        # Create a new user
        CustomUserModel.objects.create_user(
            username=username,
            full_name=full_name,
            email=email,
            password=password,
            role=role
        )

        return redirect('login_page')  # Redirect to the same page after registration

    return render(request, 'auth/register_page.html') 

def login_page(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user :
            login(request, user)
            return redirect('home_page')  # Redirect to home page after successful login

    return render(request, 'auth/login_page.html') 

def home_page(request):
    return render(request, 'auth/home_page.html') 

def logoot_page(request):
    logout(request)
    return redirect('login_page')  


def add_category(request):
    if request.method == "POST":
        category_form = CategoryForm(request.POST)
        if category_form.is_valid():
            category_form.save()
            return redirect("category_list")
    else:
        category_form = CategoryForm()
    context = {
        "category_form": category_form,
        "title": "Add Category"
    }
        
    return render(request, "Category/add_category.html", context)  

def category_list(request):
    category_data = CategoryModel.objects.all() 
    context = {
        "category_data":category_data
    }
    return render(request, "Category/category_list.html", context)  

def edit_category(request, c_id):
    category_data = CategoryModel.objects.get(id = c_id)
    
    if request.method == "POST":
        category_form = CategoryForm(request.POST, instance=category_data)
        if category_form.is_valid():
            category_form.save()
            return redirect("category_list")
    else:
        category_form = CategoryForm(instance=category_data) 
    context = {
        "category_form": category_form,
        "title": "Edit Category"
    }
    
    
    return render(request, "Category/edit_category.html", context)  

def delete_category(request, c_d):
    category_data = CategoryModel.objects.get(id = c_d)
    category_data.delete()
    return redirect('category_list') 

def add_product(request):
    if request.method =="POST":
        product_form = ProductForm(request.POST, request.FILES)
        if product_form.is_valid():
            product_data = product_form.save(commit=False) 
            product_data.seller = request.user 
            product_data.save() 
            return redirect("product_list") 
    else:
        product_form = ProductForm()
    context = {
        "product_form":product_form ,
        "title": "Add Product"
    }
        
    
    return render(request, "Products/add_product.html", context)

def product_list(request):
    if request.user.role == "Seller":
        product_data = ProductModel.objects.filter(seller = request.user)
    else:
        product_data = ProductModel.objects.all() 
    context = {
        "product_data":product_data 
        
    }
    return render(request, "Products/product_list.html", context)  

def edit_product(request, e_p):
    data_product = ProductModel.objects.get(id = e_p)
    if request.method =="POST":
        product_form = ProductForm(request.POST, request.FILES, instance=data_product) 
        if product_form.is_valid():
            product_data = product_form.save(commit=False) 
            product_data.seller = request.user 
            product_data.save() 
            return redirect("product_list") 
    else:
        product_form = ProductForm(instance=data_product)
    context = {
        "product_form":product_form , 
        "title": "Edit Product" 
    }
    return render(request, "Products/edit_product.html", context)   

def delete_product(request, d_id):
    ProductModel.objects.get(id = d_id).delete()
    return redirect("product_list") 
    
    


#-------------Order--------
def add_order(request):
    if request.method == "POST":
        order_form = OrderForm(request.POST)
        if order_form.is_valid():
            order_data = order_form.save(commit=False)
            order_data.customer = request.user 
            order_data.total_price = order_data.quantity * order_data.product.price 
            order_data.order_status = 'Pending'
            order_data.save() 
            product_data = ProductModel.objects.get(id = order_data.product.id)
            product_data.stock_quantity -= order_data.quantity
            product_data.save() 
            return redirect("order_list") 
            
    else:
        order_form = OrderForm()
    context = {
        "order_form":order_form,
        "title":'Add order' 
    }
            
    return render(request, "Order/add_order.html", context)  

def order_list(request):
    order_data = OrderModel.objects.all()
    context = {
        "order_data":order_data 
    }
    return render(request, "Order/order_list.html", context)  


def order_cancellation(request, o_id):
    order_data = OrderModel.objects.get(id = o_id)
    order_data.order_status = 'Cancelled'
    order_data.save() 
    product_data = ProductModel.objects.get(id = order_data.product.id)
    product_data.stock_quantity += order_data.quantity
    product_data.save() 
    return redirect("order_list") 

def order_confirmation(request, o_id):
    order_data = OrderModel.objects.get(id = o_id)
    order_data.order_status = 'Confirmed'
    order_data.save()  
    product_data = ProductModel.objects.get(id = order_data.product.id)
    product_data.stock_quantity +=order_data.quantity
    product_data.save()
    return redirect("order_list")  