from django.shortcuts import render,get_object_or_404

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import authentication,permissions
from rest_framework import serializers
from rest_framework.generics import RetrieveUpdateDestroyAPIView

from module.models import Module

from task.models import Task
from task.serializer import TaskSerializer
from task.permission import IsYou


class TaskCreateView(APIView):

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [permissions.IsAuthenticated]

    def post(self,request,pk=None):

        module_id = pk

        module_object = get_object_or_404(Module,id=module_id)

        if module_object.trainer != request.user:

            raise serializers.ValidationError("You can't add task in this module")

        serializers_instance = TaskSerializer(data=request.data)

        if serializers_instance.is_valid():

            serializers_instance.save(created_by=request.user,module=module_object)

            return Response(data=serializers_instance.data)

        return Response(data=serializers_instance.errors)

class TaskRetrieveUpdateDeleteView(RetrieveUpdateDestroyAPIView):

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [IsYou]

    serializer_class = TaskSerializer

    queryset = Task.objects.all()