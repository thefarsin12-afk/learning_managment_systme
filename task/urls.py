from django.urls import path

from task.views import TaskCreateView
from task.views import TaskRetrieveUpdateDeleteView

urlpatterns = [

    path('<int:pk>/assignment/',TaskCreateView.as_view()),
    
    path('assignment/<int:pk>/',TaskRetrieveUpdateDeleteView.as_view()),
]