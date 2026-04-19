from django.views.generic import TemplateView
class IndexView(TemplateView):
    template_name = 'index.html'

class MahsulotlarView(TemplateView):
    template_name = 'mahsulotlar.html'

class BlogView(TemplateView):
    template_name = 'blog.html'

class CheckoutView(TemplateView):
    template_name = 'checkout.html'

class ConfirmView(TemplateView):
    template_name = 'confirm-password.html'

class ForgetPasswordView(TemplateView):
    template_name = 'forgot-password.html'

class ResetPasswordView(TemplateView):
    template_name = 'reset-password.html'

class LoginView(TemplateView):
    template_name = 'login.html'

class RegisterView(TemplateView):
    template_name = 'register.html'

class SavatchaView(TemplateView):
    template_name = 'savatcha.html'

class AloqaView(TemplateView):
    template_name = 'aloqa.html'