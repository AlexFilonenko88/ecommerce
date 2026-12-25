from django.urls import path

from apps.sellers.views import SellerProductsView, SellerProductView, SellersView

urlpatterns = [
    path("", SellersView.as_view()),
    path("products/", SellerProductsView.as_view()),
    path("products/<slug:slug>/", SellerProductView.as_view()),
]
