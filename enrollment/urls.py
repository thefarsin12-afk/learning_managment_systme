from django.urls import path

from enrollment.views import EnrollmentCreateView
from enrollment.views import EnrollmentRetrieveUpdateDeleteView

urlpatterns = [

    path('<int:pk>/activity/',EnrollmentCreateView.as_view()),

    path('activity/<int:pk>/',EnrollmentRetrieveUpdateDeleteView.as_view()),
    
]