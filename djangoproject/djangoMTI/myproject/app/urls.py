from django.urls import path
from . import views

urlpatterns = [
    path('',                     views.home,                   name='home'),
    path('login/',               views.login_view,             name='login'),
    path('register/',            views.register_view,          name='register'),
    path('logout/',              views.logout_view,            name='logout'),
    path('food-substitute/',     views.food_substitute_page,   name='food_substitute'),
    path('api/food-substitute/', views.food_substitute_search, name='food_substitute_api'),
    path('api/food-all/',        views.food_substitute_all,    name='food_all_api'),
]