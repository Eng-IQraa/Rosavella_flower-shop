
from . views import  index
from . import  views
from django.urls import  path

urlpatterns = [
    path('', views.index, name='home'),
    path('product/<int:id>/', views.productDetail, name='productDetail'),
    path('orders', views.useroders, name='orders'),
    path('my_orders/', views.my_orders, name='my_orders'),
]