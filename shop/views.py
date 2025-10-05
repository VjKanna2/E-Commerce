from django.shortcuts import render, redirect
from .models import *
from django.contrib import messages
from django.http import HttpResponse, JsonResponse
from .forms import UserRegForm
from django.contrib.auth import authenticate, login, logout
import json

# Create your views here.
def home(request):
    products = Product.objects.filter(trending=1)
    return render(request, 'index.html', {'products': products} )

def categories(request):
    categories = Category.objects.filter(status=0)
    return render(request, 'categories.html', {'categories': categories})

def categoriesview(request,name):
    if(Category.objects.filter(name=name, status=0)):
        products = Product.objects.filter(category__name = name)
        # products = Product.objects.filter(category__name = name, product_image__isnull = True)
        return render(request, 'products.html', {'products': products, 'productCategory': name})
    else:
        messages.warning(request, 'No Such Products Found')
        return redirect('categories')
    
def product_details(request, cname, pname):
    if(Category.objects.filter(name=cname,status=0)):
        if(Product.objects.filter(name=pname,status=0)):
            product = Product.objects.filter(name=pname,status=0).first()
            return render(request, 'productDetails.html', {'product':product})
    else:
        return HttpResponse("<h3>Product Not Found</h3>")

def register(request):
    form = UserRegForm()
    if request.method == 'POST':
        form = UserRegForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Registration Successful.!')
            return redirect('/login')
    return render(request, 'register.html', {'form': form})

def login_page(request):
    if request.user.is_authenticated:
        return redirect('/')
    else:
        if request.method == 'POST':
            name = request.POST.get('username')
            pword = request.POST.get('password')
            user = authenticate(username=name, password=pword)
            if user is not None:
                login(request, user)
                messages.success(request, 'Login Successful.!')
                return redirect('home')
            else:
                messages.error(request, 'Invalid Credentials.!')
                return redirect('/login')
    return render(request, 'login.html')

def logout_user(request):
    logout(request)
    messages.success(request, 'Logout Successful.!')
    return redirect('/')

def add_to_cart(request):
    if request.headers.get('x-requested-with')=='XMLHttpRequest':
        if request.user.is_authenticated:
            data = json.load(request)
            product_qty = data['p_quantity']
            product_id = data['pid']
            product_status = Product.objects.get(id=product_id)
            if product_status:
                if Cart.objects.filter(user=request.user, product_id=product_id):
                    return JsonResponse({'status': 'Product was already in Cart'}, status=200)
                else:
                    if product_status.quantity >= product_qty:
                        Cart.objects.create(user = request.user, product_id=product_id, quantity=product_qty)
                        return JsonResponse({'status': 'Added to Cart'}, status=200)
                    else:
                        return JsonResponse({'status': 'Stock Not Available'}, status=200)
        else:
            return JsonResponse({'status':'Please Login'}, status=200)
    else:
        return JsonResponse({'status':'Invalid'}, status=200)

def cart_Page(request):
    if request.user.is_authenticated:
        cart = Cart.objects.filter(user=request.user)
        return render(request, 'cart.html', {'cart':cart})
    else:
        return redirect('home')
    
def remove_from_cart(request, c_id):
    cartItem = Cart.objects.get(id=c_id)
    cartItem.delete()
    return redirect('cart')

def add_to_fav(request):
    if request.headers.get('x-requested-with')=='XMLHttpRequest':
        if request.user.is_authenticated:
            data = json.load(request)
            product_id = data['pid']
            product_status = Product.objects.get(id=product_id)
            if product_status:
                if Favorite.objects.filter(user=request.user, product_id=product_id):
                    return JsonResponse({'status': 'Product was already in Wishlist'}, status=200)
                else:
                    Favorite.objects.create(user=request.user, product_id=product_id)
                    return JsonResponse({'status': 'Added to Wishlist'}, status=200)
        else:
            return JsonResponse({'status':'Please Login'}, status=200)
    else:
        return JsonResponse({'status':'Invalid'}, status=200)

def fav(request):
    if request.user.is_authenticated:
        fav = Favorite.objects.filter(user=request.user)
        return render(request, 'fav.html', {'fav':fav})
    else:
        return redirect('home')
    
def remove_from_fav(request, f_id):
    favItem = Favorite.objects.get(id=f_id)
    favItem.delete()
    return redirect('fav')