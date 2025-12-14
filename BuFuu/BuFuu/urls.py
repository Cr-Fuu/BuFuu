from django.contrib import admin
from django.urls import path, include
from BuFuuApp import views
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views
from django.conf import settings
from BuFuuApp.views import agregar_al_carrito, register, actualizar_cantidad
from BuFuuApp.views import ProductoViewSet, CarritoViewSet, ItemCarritoViewSet
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'productos', ProductoViewSet, basename='producto')
router.register(r'carritos', CarritoViewSet, basename='carrito')
router.register(r'items', ItemCarritoViewSet, basename='itemcarrito')

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('menu/', views.menu, name='menu'),
    path('carrito/', views.carrito_compras, name='carrito_compras'),
    path('checkout/', views.simple_checkout, name='checkout'),
    path('agregar_al_carrito/<int:producto_id>/', agregar_al_carrito, name='agregar_al_carrito'),
    path('carrito/actualizar/<int:item_id>/', actualizar_cantidad, name='actualizar_cantidad'),
    path('eliminar_del_carrito/<int:item_id>/', views.eliminar_del_carrito, name='eliminar_del_carrito'),
    path('pagar/', views.pagar, name='pagar'),
    path('register/', register, name='register'),
    path('accounts/login/', auth_views.LoginView.as_view(), name='login'),
    path('accounts/logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('boleta/', include('FuuApps2.urls')),
    path('api/', include(router.urls)),
    path('admin/', admin.site.urls),
    path('agregar_producto/', views.agregar_producto, name='agregar_producto'),
    path('actualizar_nombre/<int:producto_id>/', views.actualizar_nombre, name='actualizar_nombre'),
    path('actualizar_precio/<int:producto_id>/', views.actualizar_precio, name='actualizar_precio'),
    path('actualizar_estrellas/<int:producto_id>/', views.actualizar_estrellas, name='actualizar_estrellas'),
    path('eliminar_producto/<int:producto_id>/', views.eliminar_producto, name='eliminar_producto'),
    path('menu/<int:producto_id>/', views.menu, name='menu'),
    path('quienes-somos/', views.quienes_somos, name='quienes_somos'),
    path('password_reset/', 
         auth_views.PasswordResetView.as_view(template_name='registration/password_reset_form.html'), 
         name='password_reset'),
    path('password_reset/done/', 
         auth_views.PasswordResetDoneView.as_view(template_name='registration/password_reset_done.html'), 
         name='password_reset_done'),
    path('reset/<uidb64>/<token>/', 
         auth_views.PasswordResetConfirmView.as_view(template_name='registration/password_reset_confirm.html'), 
         name='password_reset_confirm'), 
    path('reset/done/', 
         auth_views.PasswordResetCompleteView.as_view(template_name='registration/password_reset_complete.html'), 
         name='password_reset_complete'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT) 
