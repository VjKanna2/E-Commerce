from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('categories', views.categories, name='categories'),
    path('categories/<str:name>', views.categoriesview, name='categories'),
    path('categories/<str:cname>/<str:pname>', views.product_details, name='product_details'),
    path('register', views.register, name='register'),
    path('login', views.login_page, name='login'),
    path('logout', views.logout_user, name='logout'),
    path('addtocart', views.add_to_cart, name='addtocart'),
    path('cart', views.cart_Page, name='cart'),
    path('remove/<str:c_id>', views.remove_from_cart, name='remove_from_cart'),
    path('addtofav', views.add_to_fav, name='addtofav'),
    path('fav', views.fav, name='fav'),
    path('remove_from_fav/<str:f_id>', views.remove_from_fav, name='remove_from_fav'),
]