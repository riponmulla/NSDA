from django import forms
from .models import *


class CategoryForm(forms.ModelForm):

    class Meta:
        model = CategoryModel
        fields = '__all__'

        widgets = {
            'created_at': forms.DateInput(attrs={'type': 'date'})
        }   
        
class ProductForm(forms.ModelForm):
    class Meta:
        model = ProductModel 
        fields = '__all__' 
        exclude = ['seller']  
        
class OrderForm(forms.ModelForm):
    class Meta:
        model = OrderModel 
        fields = ['product', 'quantity'] 