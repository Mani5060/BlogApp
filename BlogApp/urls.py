from django.urls import path
from BlogApp import views

from django.conf.urls.static import static
from django.conf import settings
# from BlogApp import views
from .views import form_content


urlpatterns = [
    path('content', views.form_content,name='form_content'),
    path('dashboard',views.dashboard),
    path('medit/<mid>',views.medit),
    path('mdelete/<mid>',views.mdelete),
    path('register',views.User_register),
    path('login',views.user_login),
    path('logout',views.user_logout),
    path('price',views.price),
    path('pay',views.pay),
    path('paymentsuccess',views.paymentsuccess)
]
