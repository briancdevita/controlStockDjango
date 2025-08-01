from django.contrib import admin

from .models import Category, Product


# admin.site.register(Category)
# admin.site.register(Product)



class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)


class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'stock', 'price', 'created_at')
    list_filter = ('category', 'created_at')
    search_fields = ('name', 'description')
    date_hierarchy = 'created_at'

admin.site.register(Category, CategoryAdmin)
admin.site.register(Product, ProductAdmin)