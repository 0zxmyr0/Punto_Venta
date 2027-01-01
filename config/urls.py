from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import path

from tienda import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.inicio, name='inicio'),
    path('login/', auth_views.LoginView.as_view(template_name='tienda/login.html'), name='login'),
    path('vender/<int:producto_id>/', views.vender, name='vender'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]

from django.conf import settings
from django.conf.urls.static import static

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
