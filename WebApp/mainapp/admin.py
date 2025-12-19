from django.contrib import admin
from .models import Category, Product

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'image')
    search_fields = ('name',)
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'category', 'old_price', 'is_bestseller', 'rating', 'reviews_count')
    list_filter = ('category', 'is_bestseller')
    search_fields = ('name',)
    prepopulated_fields = {'slug': ('name',)}