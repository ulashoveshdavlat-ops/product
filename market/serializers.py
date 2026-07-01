# class CarCreateSerializer(serializers.Serializer):
#     title = serializers.CharField(max_lenth=200)
#     price = serializers.IntegerField()
#
#     def create(self, validated_data):
#         title = self.validated_data.get('title').upper()
#         price = self.validated_data.get('price')
#         return Car.objects.create(
#             title=title,
#             price=price
#
#         )
#
#     def update(self, instance, validated_data):
#         instance.title = self.validated_data.get('title', instance.title)
#         instance.price = self.validated_data.get('price', instance.price)
#         instance.save()
#         return instance
#
#
# class CarDestroySerializer(serializers.Serializer):
#     id = serializers.IntegerField()
from rest_framework import serializers

from page.models import FIFA


class FIFASerializer(serializers.ModelSerializer):
    class Meta:
        model=FIFA
        fields=[
            'id',
            'title',
            'team_count',
            'address'
        ]
        extra_kwargs={
            'read_only':'id'
        }
