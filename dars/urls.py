from django.urls import path
from .views import TelefonListCreateApiView, TelefonDetailApiView, NoutbookDetailApiView, NoutbookSeralizerApiView, TelevizorSeralizerApiView, TelevizorDetailApiView, StudentSeralizerApiView, StudentDetailApiView



urlpatterns = [
    path('telefon/', TelefonListCreateApiView.as_view()),
    path('telefon/<int:pk>/', TelefonDetailApiView.as_view()),
    path('nootbook/', NoutbookSeralizerApiView.as_view()),
    path('televizor/', TelevizorSeralizerApiView.as_view()),
    path('student/', StudentSeralizerApiView.as_view()),
    path('nootbook/<int:pk>/', NoutbookDetailApiView.as_view()),
    path('televizor/<int:pk>/', TelevizorDetailApiView.as_view()),
    path('student/<int:pk>/', StudentDetailApiView.as_view()),
]
