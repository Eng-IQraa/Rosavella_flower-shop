from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect

from users.forms import userCreationForm


# Create your views here.
def useRegistration(request):
    page="register"
    form1 = userCreationForm()


    if request.method == 'POST':
        form1 = userCreationForm(request.POST)

        #     # form2 = userRegistraion(request.POST, request.FILES)
        if form1.is_valid():
            # form1.save()
            user = form1.save(commit=False)
            user.is_active = False
            user.save()


            return redirect("login")
        #         user.save()
        #         # form2.save()
    context = {
        'form1': form1,

        "page":page
    }
    return render(request, "userRegistration.html", context)
def loginpage (request):
    page = 'login'
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username = username, password = password)

        if user is not None :
            login(request ,user)
            return redirect("/")

    return render(request , "userRegistration.html", {'page':page})
