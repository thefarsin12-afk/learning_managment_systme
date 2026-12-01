from rest_framework import serializers

from enrollment.models import Enrollment

from course.models import Course
from course.serializer import CourseSerializer

class EnrollmentSerializer(serializers.ModelSerializer):

    course = CourseSerializer(read_only=True)

    class Meta:

        model = Enrollment

        fields = "__all__" 

        read_only_fields = ["id",
                            "course",
                            "created_by",
                            "created_at",
                            "updated_at"]

    