from django.contrib import admin
from django.urls import path
from products import views # This grabs your product catalog logic

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.product_list, name='catalog'), # This changes the homepage to your catalog
]