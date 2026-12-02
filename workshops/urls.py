
from django.urls import path
from . import views

urlpatterns = [

    # Homepage
    path('', views.home, name='home'),

    # Authentication
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='user_login'),
    path('logout/', views.logout_view, name='user_logout'),

    # User pages
    path('workshops/', views.workshop_list, name='workshop_list'),
    path('proposal/', views.proposal, name='proposal'),
    path('success/', views.proposal_success, name='proposal_success'),
    path('profile/', views.profile, name='profile'),

    # Admin-only CRUD
    path('workshops/add/', views.workshop_create, name='workshop_create'),
    path('workshops/edit/<int:id>/', views.workshop_update, name='workshop_update'),
    path('workshops/delete/<int:id>/', views.workshop_delete, name='workshop_delete'),

]
