from django.urls import path, include
from rest_framework.routers import DefaultRouter, SimpleRouter

from .views import (UserProfileViewSet, CategoryListAPIView,
                    CategoryDetailAPIView, SubCategoryListAPIView,
                    ProductListAPIView, ProductDetailAPIView,
                    ProductImageViewSet, ReviewViewSet,
                    SubCategoryDetailAPIView, RegisterView, CustomLoginView, LogoutView,
                    CartViewSet, CartItemViewSet)

router = SimpleRouter()
router.register('users', UserProfileViewSet)
router.register('productImage', ProductImageViewSet)
router.register('review', ReviewViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('category/',CategoryListAPIView.as_view(), name='category_list'),
    path('category/<int:pk>/', CategoryDetailAPIView.as_view(), name='category_detail'),
    path('subcategory/',SubCategoryListAPIView.as_view(), name='subcategory_list'),
    path('subcategory/<int:pk>/', SubCategoryDetailAPIView.as_view(), name='subcategory_detail'),
    path('product/',ProductListAPIView.as_view(), name='product_list'),
    path('products/<int:pk>/', ProductDetailAPIView.as_view(), name='product_detail'),
    path('cart/',CartViewSet.as_view(), name='cart_detail'),
    path('cart_items/', CartItemViewSet.as_view({'get': 'list', 'post':'create'})),
    path('cart_items/<int:pk>/',CartItemViewSet.as_view({'put': 'update', 'delete': 'destroy'})),
]