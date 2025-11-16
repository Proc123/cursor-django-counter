from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    # 認証
    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='diary_app/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    
    # ユーザー
    path('users/', views.user_list, name='user_list'),
    
    # 日記CRUD
    path('', views.diary_list, name='diary_list'),
    path('diary/create/', views.diary_create, name='diary_create'),
    path('diary/<int:pk>/', views.diary_detail, name='diary_detail'),
    path('diary/<int:pk>/edit/', views.diary_edit, name='diary_edit'),
    path('diary/<int:pk>/delete/', views.diary_delete, name='diary_delete'),
    # 印刷
    path('diary/print/', views.diary_print_list, name='diary_print_list'),
    path('diary/<int:pk>/print/', views.diary_print_detail, name='diary_print_detail'),
]


