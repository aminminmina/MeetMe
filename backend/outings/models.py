from django.conf import settings
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models

from modules.preference_settings.preferences import AVAILABLE_CATEGORIES


class Location(models.Model):
    lat = models.FloatField(validators=[MinValueValidator(-90), MaxValueValidator(90)])
    lon = models.FloatField(validators=[MinValueValidator(-180), MaxValueValidator(180)])

    class Meta:
        abstract = True


class Venue(Location):
    name = models.CharField(max_length=180, unique=True)
    category = models.CharField(max_length=40, choices=[(x, x) for x in sorted(AVAILABLE_CATEGORIES)])
    avg_check = models.PositiveIntegerField()

    def __str__(self):
        return self.name


class Room(models.Model):
    code = models.CharField(max_length=6, unique=True)
    title = models.CharField(max_length=100)
    organizer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    catalog = models.JSONField(null=True, blank=True)
    result = models.JSONField(null=True, blank=True)

    @property
    def status(self):
        return "completed" if self.result else "active"

    def __str__(self):
        return f"{self.code} · {self.title}"


class Member(models.Model):
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name="members")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["room", "user"], name="one_membership")
        ]

    def __str__(self):
        return f"{self.room.code} · {self.user.username}"


class Preference(Location):
    member = models.OneToOneField(Member, on_delete=models.CASCADE, related_name="preference")
    address = models.CharField(max_length=250)
    budget = models.FloatField()
    categories = models.JSONField()

    class Meta:
        constraints = [
            models.CheckConstraint(condition=models.Q(budget__gt=0), name="positive_budget")
        ]


class Vote(models.Model):
    member = models.ForeignKey(Member, on_delete=models.CASCADE, related_name="votes")
    venue = models.ForeignKey(Venue, on_delete=models.PROTECT)
    liked = models.BooleanField()

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["member", "venue"], name="one_vote")
        ]
