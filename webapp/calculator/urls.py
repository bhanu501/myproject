from django.contrib import admin
from django.urls import path,include
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('hi/',views.display),
    path('home/',views.home),
    path('login/',views.login),
    path('signup/',views.signup),
]