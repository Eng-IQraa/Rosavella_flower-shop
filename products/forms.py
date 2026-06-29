from django.forms import ModelForm

from products.models import orders, odersUser


class productoder(ModelForm):


    class Meta:
        model = orders
        fields = ['firstname', 'lastname','phone_number' , 'productname']


class orderuserelationform(ModelForm):


    class Meta:
        model = odersUser
        fields = ['user', 'order']