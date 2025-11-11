from django.urls import path
from . import views

urlpatterns = [
    path('', views.transcript_list, name='transcript_list'),
    path('add_transcript/', views.add_transcript, name='add_transcript'),
    path('edit/<int:pk>/', views.edit_transcript, name='edit_transcript'),
    path('delete/<int:pk>/', views.delete_transcript, name='delete_transcript'),
    path('dashboard/', views.dashboard, name='dashboard'),

    # NEW: Blockchain page
    path('blockchain/', views.blockchain_view, name='blockchain_view'),
    path('verify_chain/', views.verify_chain, name='verify_chain'),
    path('blockchain_records/', views.blockchain_records, name='blockchain_records'),
]
