from django.db import models
from django.contrib.auth.models import AbstractUser



class CustomUserModel(AbstractUser):

    ROLE_TYPE = (
        ('Admin', 'Admin'),
        ('Seller', 'Seller'),
        ('Customer', 'Customer'),
    )

    full_name = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    role = models.CharField(max_length=20, choices=ROLE_TYPE)

    def __str__(self):
        return f"{self.username} ({self.role})"


# ==============================
# Category Model
# ==============================
class CategoryModel(models.Model):

    category_name = models.CharField(max_length=150)
    description = models.TextField()
    created_at = models.DateField()

    def __str__(self):
        return self.category_name


# ==============================
# Product Model
# ==============================
class ProductModel(models.Model):

    seller = models.ForeignKey(
        CustomUserModel,
        on_delete=models.CASCADE,
        related_name="seller_products",
        limit_choices_to={'role': 'Seller'} 
    )

    category = models.ForeignKey(
        CategoryModel,
        on_delete=models.CASCADE,
        related_name="category_products"
    )

    product_name = models.CharField(max_length=200)
    product_description = models.TextField()

    product_image = models.ImageField(
        upload_to='product_images/'
    )

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    stock_quantity = models.PositiveIntegerField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.product_name


# ==============================
# Order Model
# ==============================
class OrderModel(models.Model):

    ORDER_STATUS = (
        ('Pending', 'Pending'),
        ('Confirmed', 'Confirmed'),
        ('Cancelled', 'Cancelled'),
    )

    customer = models.ForeignKey(
        CustomUserModel,
        on_delete=models.CASCADE,
        related_name="customer_orders",
        limit_choices_to={'role': 'Customer'}
    )

    product = models.ForeignKey(
        ProductModel,
        on_delete=models.CASCADE,
        related_name="product_orders"
    )

    quantity = models.PositiveIntegerField()

    total_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        blank=True
    )

    order_status = models.CharField(
        max_length=20,
        choices=ORDER_STATUS,
        default='Pending'
    )

    ordered_at = models.DateTimeField(auto_now_add=True)

    # auto calculate total price
    def save(self, *args, **kwargs):
        self.total_price = self.product.price * self.quantity
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.customer.username} - {self.product.product_name}"

# Create your models here.
