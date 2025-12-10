from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator, MaxValueValidator
from phonenumber_field.modelfields import PhoneNumberField

class UserProfile(AbstractUser):
    age = models.IntegerField(validators=[MinValueValidator(18), MaxValueValidator(70)],
                              null=True,blank=True
                              )
    phone_number =  PhoneNumberField(blank=True,null=True)
    profile_image = models.ImageField(blank=True,
                                      )
    STATUS_CHOICES = (('Diamond', 'Diamond'),
                      ('Gold', 'Gold'),
                      ('Bronze', 'Bronze'),
                      ('simple','Simple'),
                      )
    status = models.CharField(max_length=32, choices=STATUS_CHOICES, default='simple')
    create_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.first_name}, {self.last_name}'

class Category(models.Model):
    category_image = models.ImageField(upload_to='category_images')
    category_name = models.CharField(max_length=32, unique=True)

    def __str__(self):
        return self.category_name

class SubCategory(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='sub_category')
    sub_category_name = models.CharField(max_length=32, unique=True)

    def __str__(self):
        return self.sub_category_name

class Product(models.Model):
    sub_category = models.ForeignKey(SubCategory, on_delete=models.CASCADE, related_name='products')
    product_name = models.CharField(max_length=32)
    price = models.PositiveIntegerField()
    article_number = models.PositiveIntegerField(unique=True)
    description = models.TextField()
    video = models.FileField(upload_to='product_videos',null=True,blank=True)
    product_type = models.BooleanField(default=False)
    create_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.product_name




class ProductImage(models.Model):
    product_image = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='product_images')
    image = models.ImageField(upload_to='product_images')

    def __str__(self):
        return f'{self.product_image}'

class Review(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    text = models.TextField()
    stars = models.PositiveIntegerField(choices=[(i, str (i)) for i in range(1,6)])
    add_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.user}, {self.product}'

class Cart(models.Model):
    user = models.OneToOneField(UserProfile, on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.user}'

    def get_total_price(self):
        return sum([i.get_total_price() for i in self.items.all()])


class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):

        return f'{self.cart},{self.quantity}'


    def get_total_price(self):
        return self.quantity * self.product.price









