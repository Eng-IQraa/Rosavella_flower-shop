from django.contrib import admin

from products.models import products, orders, odersUser


# Register your models here.
class displayProducts(admin.ModelAdmin):
    list_display = ("name","price" , "stock")

admin.site.register(products, displayProducts)
class displayorders(admin.ModelAdmin):
    list_display = ("firstname","lastname","phone_number")


admin.site.register(orders, displayorders)
class displayrelation(admin.ModelAdmin):
    list_display = ("user","order" )


admin.site.register(odersUser, displayrelation)