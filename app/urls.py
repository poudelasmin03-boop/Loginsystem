from django.urls import path
from .views  import home_views
from .views import login_views,logout_views,register_views,home_views,services

urlpatterns = [
  
    path('', home_views, name='home'),
    path('register/', register_views, name='register'),
    path('login/', login_views, name='login'),
    path('logout/',logout_views,name="logout"),
    path('services/',services,name="service")
]