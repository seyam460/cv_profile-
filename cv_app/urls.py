from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('create/', views.create_cv, name='create_cv'),
    path('preview/<int:cv_id>/', views.preview_cv, name='preview_cv'),
    path('download/<int:cv_id>/', views.download_pdf, name='download_pdf'),
]

