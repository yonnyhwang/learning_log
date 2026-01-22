"""为应用程序users定义URL模式。"""

from django.urls import path, include
from django.contrib.auth.views import LogoutView
from . import views

app_name = 'users'
urlpatterns = [
    #自定义 logout，允许 GET
    path('logout/', LogoutView.as_view(), name='logout'),
    #包含默认的身份认证URL。
    path('', include('django.contrib.auth.urls')),
    # 注册页面
    path('register/', views.register, name='register'),
]
