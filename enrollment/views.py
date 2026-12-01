from django.shortcuts import render

from rest_framework.views import APIView
from rest_framework.response import Response

from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework import permissions

from course.models import Course

from enrollment.serializers import EnrollmentSerializer


class EnrollmentCreateView(APIView):

    authentication_classes = [JWTAuthentication]

    permission_classes = [permissions.IsAuthenticated]

    def post(self,request,pk=None):

        course_id = pk

        course_object =  Course.objects.get(id=course_id)

        form_data = request.data

        serializer_instance = EnrollmentSerializer(data=form_data)

        if serializer_instance.is_valid():

            serializer_instance.save(created_by=request.user,course=course_object)

            return Response(data=serializer_instance.data)

        return Response(data=serializer_instance.errors)