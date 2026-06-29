from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404, redirect

from .forms import productoder
from .models import products, orders


def index(request):
    myproducts = products.objects.all()
    return render(request, 'index.html', {'products': myproducts})


def productDetail(request, id):
    product = get_object_or_404(products, products_id=id)
    return render(request, 'productDetail.html', {'product': product})


@login_required(login_url='login')
def useroders(request):

    ordersform = productoder()
    productsorderd = request.GET.get('product')

    if request.method == 'POST':

        ordersform = productoder(request.POST)

        if ordersform.is_valid():
            instance = ordersform.save(commit=False)
            instance.save()

            instance.orderdbyusers.add(request.user)
            instance.save()

            return redirect('/')

    context = {
        "ordersform": ordersform,
        "orderedproducts": productsorderd,
    }

    return render(request, "productOrder.html", context)


@login_required(login_url='login')
def my_orders(request):

    myorders = orders.objects.filter(
        orderdbyusers=request.user
    )

    return render(
        request,
        "my_orders.html",
        {"orders": myorders}
    )