from rest_framework import serializers

from module.models import Module

from lesson.models import Lessons
from lesson.serializer import LessonsSerializer

class ModuleSerializer(serializers.ModelSerializer):

    lesson = serializers.SerializerMethodField(read_only=True)

    lesson_count = serializers.SerializerMethodField(read_only=True)

    class Meta:

        model = Module

        fields = "__all__"

        read_only_fields = ["id","course","trainer","created_at","updated_at","module_number"]


    def get_lesson(self,obj):

        lesson_object = Lessons.objects.filter(module=obj)

        serailzer_insatance = LessonsSerializer(lesson_object,many=True)

        return serailzer_insatance.data

    def get_lesson_count(self,obj):

        return Lessons.objects.filter(module=obj).count()





