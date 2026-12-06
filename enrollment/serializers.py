from rest_framework import serializers

from course.serializer import CourseSerializer

from enrollment.models import Enrollment

from review.serializers import ReviewSerilazers

class EnrollmentSerializer(serializers.ModelSerializer):

    course = CourseSerializer(read_only=True)

    review = ReviewSerilazers(read_only=True)

    class Meta:

        model = Enrollment

        fields = "__all__" 

        read_only_fields = ["id",
                            "course",
                            "created_by",
                            "created_at",
                            "updated_at"]

    