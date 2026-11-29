from django.urls import path

from accounts.views import CreateTrainerView
from accounts.views import CreateSudentView
from accounts.views import TrainerProfileUpdateView
from accounts.views import GetMeTrainerProfileView
from accounts.views import StudentProfileView

from rest_framework.authtoken.views import ObtainAuthToken
from rest_framework_simplejwt.views import TokenObtainPairView,TokenRefreshView


urlpatterns = [

    # trainer registraion
    path('trainer/register/',CreateTrainerView.as_view()),

    # trainer token genareting
    path('trainer/loggin/',ObtainAuthToken.as_view()),

    #trainer profile update
    path('trainer/profile/',TrainerProfileUpdateView.as_view()),

    # trainer profile view
    path('trainer/profile/view/',GetMeTrainerProfileView.as_view()),

    # student registraion
    path('student/register/',CreateSudentView.as_view()),
    
    # student jwt loggin
    path('student/jwt/loggin/',TokenObtainPairView.as_view()),
    path('student/jwt/refresh/loggin/',TokenRefreshView.as_view()),

    path('student/profile/',StudentProfileView.as_view()),

]