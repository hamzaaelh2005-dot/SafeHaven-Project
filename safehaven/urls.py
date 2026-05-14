from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

app_name = 'safehaven'

urlpatterns = [
    path('', views.animal_list, name='animal_list'),
    path('animal/<int:animal_id>/', views.animal_detail, name='animal_detail'),
    path('login/', auth_views.LoginView.as_view(template_name='safehaven/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='safehaven:animal_list'), name='logout'),
    path('signup/', views.signup, name='signup'),
    path('animal/ajouter/', views.ajouter_animal, name='ajouter_animal'),
    path('animal/<int:animal_id>/adopter/', views.adopter_animal, name='adopter_animal'),
    path('animal/<int:animal_id>/modifier/', views.modifier_animal, name='modifier_animal'),
    path('animal/<int:animal_id>/supprimer/', views.supprimer_animal, name='supprimer_animal'),
    path('adoptions/', views.liste_adoptions, name='liste_adoptions'),
]
