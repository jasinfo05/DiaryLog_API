from django.urls import path
from . import views

urlpatterns = [
    path('view_diary/', views.view_diary),
    path('create_diary/', views.create_diary),
    path('get_diary/<int:diary_id>', views.get_diary),
    path('update_diary/<int:diary_id>', views.update_diary),
    path('delete_diary/<int:diary_id>', views.delete_diary),
]