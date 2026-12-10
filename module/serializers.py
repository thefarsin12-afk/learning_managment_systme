from rest_framework import serializers

from module.models import Module

from lesson.models import Lessons
from lesson.serializer import LessonsSerializer

from task.models import Task
from task.serializer import TaskSerializer

class ModuleSerializer(serializers.ModelSerializer):

    lesson = serializers.SerializerMethodField(read_only=True)

    lesson_count = serializers.SerializerMethodField(read_only=True)

    task = serializers.SerializerMethodField(read_only=True)

    task_count = serializers.SerializerMethodField(read_only=True)

    class Meta:

        model = Module

        fields = "__all__"

        read_only_fields = ["id","course","trainer","created_at","updated_at","module_number"]


    def get_lesson(self,obj):

        lesson_object = Lessons.objects.filter(module=obj)

        serailzer_instance = LessonsSerializer(lesson_object,many=True)

        return serailzer_instance.data

    def get_lesson_count(self,obj):

        return Lessons.objects.filter(module=obj).count()

    def get_task(self,obj):

        task_object = Task.objects.filter(module=obj)

        serializers_instance = TaskSerializer(task_object,many=True)

        return serializers_instance.data

    def get_task_count(self,obj):

        return Task.objects.filter(module=obj).count()





