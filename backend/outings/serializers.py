from . import services
from .models import Room, Venue
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError as DjangoError
from rest_framework import serializers


class RegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, trim_whitespace=False, max_length=128,
                                     style={"input_type": "password"})

    class Meta:
        model = User
        fields = ["id", "username", "password"]

    def validate(self, attrs):
        try:
            validate_password(attrs["password"], User(username=attrs["username"]))
        except DjangoError as exc:
            raise serializers.ValidationError({"password": exc.messages}) from exc
        return attrs

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)


class VenueSerializer(serializers.ModelSerializer):
    class Meta:
        model = Venue
        fields = ["id", "name", "category", "avg_check", "lat", "lon"]


class RoomSerializer(serializers.ModelSerializer):
    organizer = serializers.CharField(source="organizer.username", read_only=True)
    members = serializers.SerializerMethodField()
    invite_link = serializers.SerializerMethodField()

    class Meta:
        model = Room
        fields = ["code", "title", "organizer", "members", "invite_link", "status", "catalog", "result"]
        read_only_fields = ["code", "catalog", "result"]

    def get_members(self, obj):
        return [member.user.username for member in obj.members.all()]

    def get_invite_link(self, obj):
        return f"https://meetme.app/room/{obj.code}"

    def create(self, validated_data):
        return services.create_room(self.context["request"].user, **validated_data)


class InvitationSerializer(serializers.Serializer):
    invitation = serializers.CharField(max_length=100)


class PreferenceSerializer(serializers.Serializer):
    address = serializers.CharField(max_length=250)
    lat = serializers.FloatField()
    lon = serializers.FloatField()
    budget = serializers.FloatField()
    categories = serializers.JSONField(help_text='Например, ["агропарк", "экоферма"]')


class VoteSerializer(serializers.Serializer):
    variant_id = serializers.IntegerField(min_value=1)
    liked = serializers.BooleanField()

    def to_internal_value(self, data):
        if isinstance(data, dict) and not hasattr(data, "getlist"):
            if type(data.get("liked")) is not bool or type(data.get("variant_id")) is not int:
                raise serializers.ValidationError({"detail": "Нужны целое variant_id и логическое liked."})
        return super().to_internal_value(data)


class EmptySerializer(serializers.Serializer):
    pass
