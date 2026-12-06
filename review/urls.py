from django.urls import path

from review.views import ReviewListView
from review.views import ReviewCreateView
from review.views import ReviewRetrieveUpdateDeleteView

urlpatterns = [

    path('feedback/',ReviewListView.as_view()),

    path('<int:pk>/feedback/',ReviewCreateView.as_view()),

    path('feedback/<int:pk>/',ReviewRetrieveUpdateDeleteView.as_view()),
]