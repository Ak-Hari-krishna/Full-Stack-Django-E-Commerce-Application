from django.urls import path
from .import views

urlpatterns=[
    path('home/',views.home,name='home'),
    path('cart/',views.cart,name='cart'),
    path('addtocart/<int:id>',views.addtocart,name='addtocart'),
    path('details/<int:id>',views.details,name='details'),
    path('',views.login_,name='login_'),
    path('register/',views.register_,name='register'),
    path('logout/',views.logout_,name='logout')
]