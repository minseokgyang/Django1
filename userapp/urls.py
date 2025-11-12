from django.urls import path
from userapp.cb_views import SignupView,LoginView,verify_email
from django.contrib.auth.views import LogoutView

urlpatterns = [
    path('signup/', SignupView.as_view(), name='signup'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('verify/', verify_email, name='verify'),
]