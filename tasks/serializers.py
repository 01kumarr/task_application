from rest_framework import serializers
from .models import Task

## NOW LETS USE MODLESERIALIZERS WHICH ALREADY COMES WITH CRUD OPERATIONS (BUT WE ALSO DEFINE OURS)

class TaskSerializer(serializers.ModelSerializer):

    user_id = serializers.IntegerField(read_only=True)

    class Meta:  # we define the sub-class(meta for db optimization such indexing, ordering, constraints)
        model = Task
        fields = ["id", "title", "description", "completed_at", "user_id"]
        read_only_fields = ["created_at", "updated_at"]


    def create(self, validated_data):
        return Task.objects.create(**validated_data)


    def update(self, instance, validated_data):
        instance.title = validated_data.get("title", instance.title)
        instance.description = validated_data.get("description", instance.description)
        instance.completed = validated_data.get("completed", instance.completed)
        instance.save()
        return instance


    def validate(self, attrs):
        # Validation logic
        return attrs