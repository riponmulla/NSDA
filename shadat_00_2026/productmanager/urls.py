from django.contrib import admin
from django.urls import path, include
from .views import * 

urlpatterns = [
    path('', register_page, name='register_page'), 
    path('login_page/', login_page, name='login_page'), 
    path('home_page/', home_page, name='home_page'), 
    path('logout_page/', logoot_page, name='logout_page'),  
    
    #Category 
    path('add_category/', add_category, name="add_category"), 
    path('category_list/', category_list, name="category_list"),  
    path('edit_category/<int:c_id>/', edit_category, name="edit_category"),  
    path('delete_category/<int:c_d>/', delete_category, name="delete_category"),  
    
    #Products
    path('add_product/', add_product, name="add_product") , 
    path('product_list/', product_list, name="product_list"),     
    path('delete_product/<int:d_id>/', delete_product, name="delete_product"),     
    path('edit_product/<int:e_p>/', edit_product, name="edit_product"),  
    
    #Order 
    path('add_order/', add_order, name="add_order") ,   
    path('order_list/', order_list, name="order_list"),    
    path('order_cancellation/<int:o_id>/', order_cancellation, name="order_cancellation"),     
    path('order_confirmation/<int:o_id>/', order_confirmation, name="order_confirmation"),     
]