
from django.contrib import admin
from django.contrib.auth.views import PasswordResetView, LogoutView
from django.urls import path

from app.views import IndexView, MahsulotlarView, BlogView, CheckoutView, ConfirmView, ResetPasswordView, LoginView, \
    RegisterView, SavatchaView, AloqaView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', IndexView.as_view(), name='index'),
    path('mahsulotlar/', MahsulotlarView.as_view(), name='mahsulotlar'),
    path('blog/', BlogView.as_view(), name='blog'),
    path('checkout/', CheckoutView.as_view(), name='checkout'),
    path('confirm-password/', ConfirmView.as_view(), name='confirm_password'),
    path('reset-password/', ResetPasswordView.as_view(), name='reset_password'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('register/', RegisterView.as_view(), name='register'),
    path('savatcha/', SavatchaView.as_view(), name='savatcha'),
    path('aloqa/', AloqaView.as_view(), name='aloqa'),
]
