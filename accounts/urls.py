from django.urls import path
from .views import (
    CustomLoginView, CustomLogoutView, signup,
    profile_view, profile_edit, CustomPasswordChangeView
)


app_name = 'accounts'


urlpatterns = [
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', CustomLogoutView.as_view(), name='logout'),
    path('signup/', signup, name='signup'),
    path('profile/', profile_view, name='profile'),
    path('profile/edit/', profile_edit, name='profile_edit'),
    path('password/change/', CustomPasswordChangeView.as_view(), name='password_change'),
]