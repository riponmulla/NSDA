from django.contrib import admin
from .models import *
# Register your models here.
admin.site.register(CustomUserModel)
admin.site.register(CategoryModel)
admin.site.register(ProductModel)   
admin.site.register(OrderModel) 