from rest_framework import serializers
from .models import Habits, HabitCompletion

class HabitsSerializer(serializers.ModelSerializer):
    # user is set from request, not provided by client
    user = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = Habits
        fields = '__all__'
        read_only_fields = ['id', 'created_at', 'user']

    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)

class HabitCompletionSerializer(serializers.ModelSerializer):
    class Meta:
        model = HabitCompletion
        fields = '__all__'
        read_only_fields = ['id']

    def validate(self, attrs):
        request = self.context.get('request')
        habit = attrs.get('habit')
        if request and habit and habit.user_id != request.user.id:
            raise serializers.ValidationError('You cannot add completions for another user\'s habit.')
        return attrs