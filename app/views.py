from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout

# Create your views here.
def home_views(request):
  return render(request,'base.html')


       
# ================= Register =================
def register_views(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
       
        if User.objects.filter(username=username).exists():
            return render(request, "regsiter.html", {
                "register_error": "Username already exists.",
               
            })

        if User.objects.filter(email=email).exists():
            return render(request, "register.html", {
                "register_error": "Email already exists.",
                
            })

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        return redirect("login")

    return render(request, "register.html")


# ================= Login =================
def login_views(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user:
            login(request, user)
            return redirect("home")

        return render(request, "login.html", {
            "login_error": "Invalid username or password.",
           
        })

    return render(request, "login.html")
      


#======logout views=====
def logout_views(request):
    logout(request)
    
    return render(request,'base.html',{'message':"Successfully logout"})

def services(request):
      return render(request,'service.html',{'message':"Successfully logout"})