from django.urls import path
from .views import Register,Leads,Assign,Deals,Advance

urlpatterns = [
    path('register/', Register.as_view()),
    path('leads/', Leads.as_view()),
    path('deals/', Deals.as_view()),
]