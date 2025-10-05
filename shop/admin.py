from django.contrib import admin
from .models import *

# Register your models here.
class AdminCategory(admin.ModelAdmin):
    list_display = ('name', 'description')

class AdminProduct(admin.ModelAdmin):
    list_display = ('name', 'description', 'trending')
    search_fields = ('name', 'description', 'category__name')

admin.site.register(Category, AdminCategory)
admin.site.register(Product, AdminProduct)