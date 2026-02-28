from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('admin-panel/', views.admin_panel, name='admin_panel'),
    path('login/', auth_views.LoginView.as_view(template_name='core/login.html'), name='login'),
    path('courses/', views.public_courses, name='public_courses'),
    path('register/<int:course_id>/', views.course_registration, name='course_registration'),
    path('groups/', views.groups_list, name='groups_list'),
    path('students/', views.students_list, name='students_list'),
    path('payments/', views.payments_list, name='payments_list'),
    path('debtors/', views.debtors_list, name='debtors_list'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),

]




