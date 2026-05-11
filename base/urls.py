from django.urls  import path
from .views import *

urlpatterns = [
    path('',home,name='home'),
    
    path('add_to_cart/<int:pk>',add_to_cart,name='add_to_cart'),
    path('cart/',cart,name='cart'),
    path('remove/<int:pk>',remove,name='remove'),
    path('sum/<int:pk>',sum,name='sum'),
    path('min/<int:pk>',min,name='min'),
    path('knowus/',knowus,name='knowus'),
    path('supportus',supportus,name='supportus')


]