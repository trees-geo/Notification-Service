from .views import Transactions
from django.urls import path

urlpatterns = [
path('transactions/', Transactions.as_view(), name="transaction"),
]