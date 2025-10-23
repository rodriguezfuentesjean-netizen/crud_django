from django.urls import path
from . import views

app_name = 'productos'

urlpatterns = [
    path('', views.ProductoListView.as_view(), name='producto_list'),
    path('create/', views.ProductoCreateView.as_view(), name='producto_create'),
    path('<int:pk>/', views.ProductoDetailView.as_view(), name='producto_detail'),
    path('<int:pk>/edit/', views.ProductoUpdateView.as_view(), name='producto_update'),
    path('<int:pk>/delete/', views.ProductoDeleteView.as_view(), name='producto_delete'),
]


